#!/usr/bin/env python3
"""GitHub OAuth 设备码流程：请求验证码 + 后台轮询令牌。
令牌写入 /var/minis/workspace/.github_token（0600），不打印。"""
import json, os, time, urllib.request, urllib.parse, urllib.error

CLIENT_ID = '178c6fc778ccc68e1d6a'  # GitHub CLI 公共 client id
SCOPE = 'repo'
TOKEN_FILE = '/var/minis/workspace/.github_token'
STATE = '/tmp/gh_device.json'
LOG = '/tmp/gh_device.log'


def post(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(),
                                 headers={'Accept': 'application/json',
                                          'User-Agent': 'minis-surge-modules'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def main():
    d = post('https://github.com/login/device/code', {
        'client_id': CLIENT_ID, 'scope': SCOPE})
    json.dump(d, open(STATE, 'w'))
    with open(LOG, 'w') as f:
        f.write(f"user_code={d['user_code']} url={d['verification_uri']} interval={d.get('interval',5)}\n")
    interval = max(5, int(d.get('interval', 5)))
    deadline = time.time() + 900
    while time.time() < deadline:
        time.sleep(interval)
        try:
            r = post('https://github.com/login/oauth/access_token', {
                'client_id': CLIENT_ID, 'device_code': d['device_code'],
                'grant_type': 'urn:ietf:params:oauth:grant-type:device_code'})
        except Exception as e:
            with open(LOG, 'a') as f:
                f.write(f"poll_error={type(e).__name__}\n")
            continue
        err = r.get('error')
        if err == 'authorization_pending':
            continue
        if err == 'slow_down':
            interval += 5
            continue
        if r.get('access_token'):
            fd = os.open(TOKEN_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, 'w') as f:
                f.write(r['access_token'])
            with open(LOG, 'a') as f:
                f.write('OK token saved\n')
            try:
                os.unlink(STATE)
            except OSError:
                pass
            return
        with open(LOG, 'a') as f:
            f.write(f"error={err} {json.dumps(r)[:200]}\n")
        return


if __name__ == '__main__':
    main()
