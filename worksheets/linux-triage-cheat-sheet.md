# Appendix C: Linux triage cheat sheet

The first minute on a sick host: one command per resource, and the column to read in each. The method behind the order is in Chapter 20, How to run a troubleshooting question, and the worked cases are in Chapter 21, Linux cases.

Say every command as one sentence: I suspect, I run, I read, I expect.

## The order

| Step | What you do | Why it comes here |
|---|---|---|
| 1 | Limit the harm: drain, roll back, fail over | Users first. Keep the host up for evidence |
| 2 | Ask 3 to 5 questions, each with a default | Scope before search |
| 3 | Logs: `uptime`, `dmesg`, `journalctl` | Free, and covers every resource |
| 4 | CPU, memory, disk, network | Utilization, saturation, errors for each |
| 5 | The process | Only when a resource points at one |
| 6 | A healthy peer | The difference is the lead |
| 7 | Mitigation, root cause, durable fix | Three endings, never blended |

## First look and logs

| Command | Read |
|---|---|
| `uptime` | Load for 1, 5, 15 minutes against `nproc`. Rising or falling? |
| `dmesg -T | tail -n 30` | `Out of memory`, I/O error, link down, read-only remount |
| `journalctl -p err -b` | Errors since boot, all units |
| `journalctl -k -b -1` | Kernel log from the previous boot, after an unexplained restart |
| `systemctl --failed` | Units in the failed state |

## CPU

| Command | Read | Worry when |
|---|---|---|
| `vmstat 1` | `r`, then `us`, `sy`, `id`, `wa`, `st` | `r` stays above the CPU count |
| `mpstat -P ALL 1` | `%usr`, `%sys`, `%iowait`, `%steal` per core | One core at 100, or steal above a few percent |
| `pidstat -u 1` | `%CPU` per process | One process owns the CPU |
| `cat cpu.stat` in the cgroup | `nr_throttled`, `throttled_usec` | Climbing: the service is hitting its quota |

The cgroup directory for a process is under `/sys/fs/cgroup`, at the path printed by `cat /proc/PID/cgroup`.

## Memory

| Command | Read | Worry when |
|---|---|---|
| `free -h` | `available`, and swap `used` | `available` is low. Ignore `free` |
| `vmstat 1` | `si`, `so` | Either stays above zero |
| `ps aux --sort=-rss | head` | `RSS` in kB | One process dominates. `VSZ` means little |
| `pidstat -r -p PID 60` | `RSS` each minute | It climbs and never flattens: a leak |
| `dmesg -T | grep -i oom` | Who was killed, `anon-rss` | `Memory cgroup` in the line means a limit |
| `cat memory.max memory.current` | The cgroup's limit and usage | Usage pressed against the limit |
| `grep -E 'Shmem|SUnreclaim' /proc/meminfo` | tmpfs and kernel slab | Memory that no process owns |

## Disk and filesystems

| Command | Read | Worry when |
|---|---|---|
| `df -h` | `Use%` per mount | A mount at 100 |
| `df -i` | `IUse%` | 100 with space to spare: out of inodes |
| `du -xh --max-depth=1 DIR | sort -h` | Biggest directories on one filesystem | Total far below what `df` reports |
| `du --inodes -x --max-depth=1 DIR` | Where the millions of small files are | One directory holds most inodes |
| `lsof +L1` | `SIZE/OFF`, `PID`, `FD` | A large deleted file is still open |
| `iostat -xz 1` | `r_await`, `w_await`, `aqu-sz`, then `%util` | Wait in tens of ms, queue above 1 |
| `pidstat -d 1` | `kB_wr/s`, `iodelay` | One writer starves the rest |
| `findmnt -o TARGET,OPTIONS` | Mounted, and `ro` or `rw` | Remounted read-only after an error |

To free a deleted file that is still open without a restart: `: > /proc/PID/fd/N`.

## Network

| Command | Read | Worry when |
|---|---|---|
| `ss -ltnp` | `Local Address:Port`, owning process | Bound to 127.0.0.1, or the port is taken |
| `ss -ti dst ADDR` | `rtt`, `cwnd`, `retrans` | Small `cwnd`, growing `retrans` |
| `nstat -az TcpRetransSegs TcpOutSegs` | Run twice, ratio of the differences | Above about 1 percent |
| `nstat -az TcpExtListenOverflows` | Accept queue overflows | Climbing |
| `ip -s link show dev IF` | `errors`, `dropped`, `missed` | Any of them climbing |
| `ethtool IF` | `Speed`, `Link detected` | Slower than its neighbors |
| `ethtool -S IF | grep -i -E 'err|crc|drop'` | NIC counters | CRC errors rising: cable or optic |
| `ping -M do -s 1472 ADDR` | Path MTU for 1500 | Large packets fail, small ones pass |

`Connection refused` means the host answered and nothing is listening. A timeout means something dropped the packet.

## One process, closely

| Command | Read |
|---|---|
| `ps -o pid,ppid,stat,lstart,cmd -p PID` | State: `R` running, `S` sleeping, `D` uninterruptible, `Z` zombie. Start time and parent |
| `cat /proc/PID/limits` | Max open files, max address space, max locked memory |
| `ls /proc/PID/fd | wc -l` | Open descriptors, against the limit |
| `strace -c -p PID` | Stop after 10 seconds. System calls by time. Slows the target |
| `pmap -x PID | tail -n 1` | Total mapped and resident. Run twice to see what grows |

## Services

| Command | Read |
|---|---|
| `systemctl status UNIT` | `Loaded`, `Active`, `Result`, and the `status=` code |
| `journalctl -u UNIT -b -n 50` | The unit's last lines this boot. `-b -1` for the previous boot |
| `systemctl cat UNIT` | The unit file and every drop-in override |
| `namei -l PATH` | Owner and mode of every directory on the way to a file |
| `sudo -u USER COMMAND` | The error the service user really gets |
| `systemctl reset-failed UNIT` | Clears the start limit before you start it again |

| Status | Meaning |
|---|---|
| `203/EXEC` | Cannot execute: wrong path, not executable, bad interpreter line |
| `217/USER` | The `User=` does not exist on this host |
| `1/FAILURE` | The program ran and chose to exit. Read the journal |
| `signal=KILL` | Something killed it. Check the OOM killer |
| `Result: timeout` | Started, never reported ready. Check `Type=` |

## History, when it is not happening now

| Command | Read |
|---|---|
| `sar -u -f FILE` | CPU for an earlier day, from the `sysstat` files under `/var/log` |
| `journalctl --since "2 hours ago" -p warning` | Logs by time and priority |

## What catches people

- The first line of `vmstat` and `iostat` is the average since boot. Read from the second line.
- Load average counts tasks blocked on I/O. High load with idle CPUs means storage, not CPU.
- `free` is not `available`. Page cache is given back under pressure, so a low `free` number on a busy host is normal.
- `%util` at 100 on an NVMe or RAID device does not prove saturation. It only means the device was never idle. Read the wait times and `aqu-sz`.
- `df` and `du` disagree when a deleted file is still open, or when files are hidden under a mount point.
- `No space left on device` with free space is inodes, a quota, or blocks reserved for root.
- `free` on the host says nothing about a container. The cgroup's `memory.max` is the real wall.
- You cannot `kill -9` a zombie or a task stuck in state `D`. The first needs its parent to reap it. The second needs the I/O to finish.
- A restart is a mitigation. Write down what you saw first, because the evidence goes with the process.
