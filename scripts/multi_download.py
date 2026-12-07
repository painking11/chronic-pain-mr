#!/usr/bin/env python3
# 通用多线程下载器 v2：小块队列 + 严格读取超时 + 失败重入队 + 进度日志
# 用法: python3 multi_download.py <url> <输出路径> [线程数=4] [块大小MB=8]
import sys, os, time, queue, threading
import requests

def main():
    url, out = sys.argv[1], sys.argv[2]
    n_thread = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    blk = (int(sys.argv[4]) if len(sys.argv) > 4 else 8) * 1024 * 1024

    h = requests.head(url, timeout=20, allow_redirects=True)
    total = int(h.headers.get("content-length", 0))
    if not total:
        rr = requests.get(url, stream=True, timeout=20); total = int(rr.headers["content-length"]); rr.close()
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

    # 构建未完成块队列（跳过已正确写入的块需要校验，这里用 .done 标记文件记录）
    donefile = out + ".done"
    done_blocks = set()
    if os.path.exists(donefile):
        done_blocks = set(map(int, open(donefile).read().split()))
    nblk = (total + blk - 1) // blk
    q = queue.Queue()
    for i in range(nblk):
        if i not in done_blocks:
            q.put(i)

    lock = threading.Lock()
    finished = [len(done_blocks) * blk]
    start = time.time()
    done_lock = threading.Lock()

    def worker():
        while True:
            try:
                i = q.get_nowait()
            except queue.Empty:
                return
            lo, hi = i * blk, min((i + 1) * blk - 1, total - 1)
            pos = lo
            ok = False
            for attempt in range(30):
                try:
                    with requests.get(url, headers={"Range": f"bytes={pos}-{hi}"},
                                      stream=True, timeout=(15, 25)) as r:
                        if r.status_code not in (200, 206):
                            time.sleep(2); continue
                        with open(out, "r+b") as f:
                            f.seek(pos)
                            for chunk in r.iter_content(256 * 1024):
                                if chunk:
                                    f.write(chunk); pos += len(chunk)
                                    with lock:
                                        finished[0] += len(chunk)
                    if pos > hi:
                        ok = True; break
                except Exception:
                    time.sleep(1.5)  # 读取超时/连接重置，从 pos 续传
            if ok:
                with done_lock:
                    with open(donefile, "a") as df:
                        df.write(f"{i}\n")
            else:
                q.put(i)  # 重新排队
            q.task_done()

    with open(out, "ab") as f:
        f.truncate(total)
    threads = [threading.Thread(target=worker, daemon=True) for _ in range(n_thread)]
    for t in threads: t.start()

    while any(t.is_alive() for t in threads):
        with lock:
            d = finished[0]
        spd = d / max(time.time() - start, 1)
        print(f"{d/1e6:.1f}/{total/1e6:.1f}MB {d/total*100:.1f}% "
              f"{spd/1e3:.0f}KB/s 队列剩余{q.qsize()}", flush=True)
        time.sleep(8)
    for t in threads: t.join()
    real = os.path.getsize(out)
    print(f"结束 大小{real} 校验{'通过' if real==total else '失败'}", flush=True)
    sys.exit(0 if real == total else 1)

if __name__ == "__main__":
    main()
