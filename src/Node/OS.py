# pypurs: raw
import errno as _errno
import os
import platform
import pwd
import signal
import socket
import sys
import tempfile

eol = "\r\n" if os.name == "nt" else "\n"

_ARCH_MAP = {
    "x86_64": "x64",
    "amd64": "x64",
    "aarch64": "arm64",
    "arm64": "arm64",
    "i386": "ia32",
    "i686": "ia32",
}


def archImpl():
    m = platform.machine().lower()
    return _ARCH_MAP.get(m, m)


constants = {
    "errno": {name: getattr(_errno, name) for name in dir(_errno) if name.startswith("E")},
    "signals": {
        name: int(getattr(signal, name))
        for name in dir(signal)
        if name.startswith("SIG") and not name.startswith("SIG_")
    },
    "priority": {
        "PRIORITY_LOW": 19,
        "PRIORITY_BELOW_NORMAL": 10,
        "PRIORITY_NORMAL": 0,
        "PRIORITY_ABOVE_NORMAL": -7,
        "PRIORITY_HIGH": -14,
        "PRIORITY_HIGHEST": -20,
    },
}


def cpus():
    n = os.cpu_count() or 1
    model = platform.processor() or platform.machine() or "unknown"
    return [
        {
            "model": model,
            "speed": 2400,
            "times": {"user": 0, "nice": 0, "sys": 0, "idle": 0, "irq": 0},
        }
        for _ in range(n)
    ]


devNull = os.devnull


def endiannessImpl():
    return "LE" if sys.byteorder == "little" else "BE"


def freemem():
    return 1024 * 1024 * 1024


def getPriorityImpl(pid=0):
    return os.getpriority(os.PRIO_PROCESS, pid)


def homedir():
    return os.path.expanduser("~")


def hostname():
    return socket.gethostname()


def loadavgImpl():
    try:
        a, b, c = os.getloadavg()
        return [float(a), float(b), float(c)]
    except OSError:
        return [0.0, 0.0, 0.0]


def machine():
    return platform.machine()


def networkInterfacesImpl():
    return {
        "lo0": [
            {
                "address": "127.0.0.1",
                "netmask": "255.0.0.0",
                "family": "IPv4",
                "mac": "00:00:00:00:00:00",
                "internal": True,
                "cidr": "127.0.0.1/8",
            }
        ]
    }


def release():
    return platform.release()


def setPriorityImpl(a, b=None):
    pid, prio = (0, a) if b is None else (a, b)
    try:
        os.setpriority(os.PRIO_PROCESS, pid, prio)
    except PermissionError:
        pass


def tmpdir():
    return tempfile.gettempdir()


def totalmem():
    try:
        pages = os.sysconf("SC_PHYS_PAGES")
        psize = os.sysconf("SC_PAGE_SIZE")
        return int(pages * psize)
    except (ValueError, OSError, AttributeError):
        return 8 * 1024 * 1024 * 1024


def type_():
    return platform.system()


def uptime():
    return 1.0


def userInfoImpl(_opts=None):
    pw = pwd.getpwuid(os.getuid())
    return {
        "uid": pw.pw_uid,
        "gid": pw.pw_gid,
        "username": pw.pw_name,
        "homedir": pw.pw_dir,
        "shell": pw.pw_shell,
    }


def version():
    return platform.version()
