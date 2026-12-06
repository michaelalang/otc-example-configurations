import datetime
import os
import socket


def send_rfc5424_tcp(
    msg: str,
    facility: int = 16,      # 16 = local0
    severity: int = 6,       # 6 = informational
    app_name: str = "myapp",
    msgid: str = "-",
    structured_data: str = "-",
    host: str = "127.0.0.1",
    port: int = 514,
    octet_counting: bool = True,
    timeout: float = 5.0,
) -> None:
    pri = (facility * 8) + severity
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    hostname = socket.gethostname()
    procid = os.getpid()

    payload = f"<{pri}>1 {timestamp} {hostname} {app_name} {procid} {msgid} {structured_data} {msg}"
    payload_bytes = payload.encode("utf-8")

    if octet_counting:
        # RFC 6587 Octet-Counting: "<length> <message>"
        framed_bytes = f"{len(payload_bytes)} ".encode("ascii") + payload_bytes
    else:
        # RFC 6587 Non-Transparent Framing: newline-terminated
        framed_bytes = payload_bytes + b"\n"

    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.sendall(framed_bytes)


def send_rfc3164_tcp(
    msg: str,
    facility: int = 16,      # 16 = local0
    severity: int = 6,       # 6 = informational
    app_name: str = "myapp",
    include_pid: bool = True,
    host: str = "127.0.0.1",
    port: int = 514,
    octet_counting: bool = False,
    timeout: float = 5.0,
) -> None:
    pri = (facility * 8) + severity
    now = datetime.datetime.now(datetime.timezone.utc)
    # RFC 3164 timestamp: "Mmm dd HH:MM:SS" with space-padded single-digit day
    timestamp = f"{now.strftime('%b')} {now.day:2d} {now.strftime('%H:%M:%S')}"
    hostname = socket.gethostname()
    tag = f"{app_name}[{os.getpid()}]" if include_pid else app_name

    # Format: <PRI>TIMESTAMP HOSTNAME TAG: MSG
    payload = f"<{pri}>{timestamp} {hostname} {tag}: {msg}"
    payload_bytes = payload.encode("utf-8")

    if octet_counting:
        framed_bytes = f"{len(payload_bytes)} ".encode("ascii") + payload_bytes
    else:
        framed_bytes = payload_bytes + b"\n"

    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.sendall(framed_bytes)


if __name__ == "__main__":
    host = os.environ.get("SYSLOG_HOST", "127.0.0.1")

    # 1. RFC 5424 (octet-counted) -> OTC syslog/rfc5424 (port 54526)
    send_rfc5424_tcp(
        "User login succeeded",
        msgid="AUTH01",
        structured_data='[meta@32473 user="alice"]',
        host=host,
        port=54526,
        octet_counting=True,
    )

    # 2. RFC 5424 (newline-delimited) -> OTC syslog/local/rfc5424 (port 54527)
    send_rfc5424_tcp(
        "User login succeeded",
        msgid="AUTH01",
        structured_data='[meta@32473 user="alice"]',
        host=host,
        port=54527,
        octet_counting=False,
    )

    # 3. RFC 3164 (newline-delimited) -> OTC syslog/local/rfc3164 (port 54528)
    send_rfc3164_tcp(
        "User login succeeded",
        host=host,
        port=54528,
        octet_counting=False,
    )
