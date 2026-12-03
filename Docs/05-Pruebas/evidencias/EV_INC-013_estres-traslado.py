"""Reproduce 'database is locked': transfer (atomic, read-then-write) vs concurrent GETs that save the session."""
import http.cookiejar
import json
import sys
import threading
import urllib.error
import urllib.request

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8010/api/v1"
ROUNDS = int(sys.argv[2]) if len(sys.argv) > 2 else 60


jar = http.cookiejar.CookieJar()


def session():
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    opener.open(BASE + "/auth/csrf/").read()
    token = next(c.value for c in jar if c.name == "csrftoken")
    return opener, token


def call(opener, token, method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("X-CSRFToken", token)
    try:
        with opener.open(req) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


opener, token = session()
status, _ = call(opener, token, "POST", "/auth/login/", {"email": "admin@robles.test", "password": "Nexora-Demo-2026"})
assert status == 200, status
token = next(c.value for c in jar if c.name == "csrftoken")
_, raw = call(opener, token, "GET", "/groups/")
groups = json.loads(raw)
groups = groups.get("results", groups) if isinstance(groups, dict) else groups
a = next(g for g in groups if g["code"] == "4-A")
b = next(g for g in groups if g["code"] == "4-B")
_, raw = call(opener, token, "GET", f"/groups/{a['id']}/")
detail = json.loads(raw)
student = detail["students"][0]["id"]

errors = {"transfer": 0, "get": 0}
stop = threading.Event()


def reader():
    while not stop.is_set():
        s, _ = call(opener, token, "GET", "/groups/")
        if s >= 500:
            errors["get"] += 1


threads = [threading.Thread(target=reader) for _ in range(3)]
for t in threads:
    t.start()
src, dst = a["id"], b["id"]
for _ in range(ROUNDS):
    s, body = call(opener, token, "POST", f"/groups/{src}/transfer/", {"student": student, "target_group": dst})
    if s == 200:
        src, dst = dst, src
    elif s >= 500:
        errors["transfer"] += 1
    else:
        print("unexpected", s, body[:200]); break
stop.set()
for t in threads:
    t.join()
print(f"transfers={ROUNDS} transfer_500={errors['transfer']} get_500={errors['get']}")
