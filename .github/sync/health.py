"""Record an occasional independent audit of the published academic profile."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import time

REPORT = Path('.github/profile-health.json')
PUBLIC = 'https://jia-qi-13141516.github.io/'
FILES = ('index.html', 'zh.html', 'portrait.jpg', 'assets/yanan.webp')
INTERVAL = 30 * 86400


def due(last_commit, now, initialized):
    return not initialized or now - last_commit >= INTERVAL


def check_file(name, sha):
    url = PUBLIC + ('' if name == 'index.html' else name) + '?v=' + sha
    try:
        live = subprocess.check_output([
            'curl', '-fsS', '--max-time', '20', '--retry', '1', '--retry-max-time', '35', url
        ], env={'PATH': os.environ['PATH']})
    except subprocess.CalledProcessError:
        return 'unavailable'
    return 'match' if live == Path(name).read_bytes() else 'mismatch'


def main():
    sha = os.environ['GITHUB_SHA']
    now = int(time.time())
    last = int(subprocess.check_output(['git', 'log', '-1', '--format=%ct']))
    files = {name: check_file(name, sha) for name in FILES}
    print('Published files:', files)
    if any(value != 'match' for value in files.values()):
        print('::warning::Published files need attention. See the health report in this run.')
    record = due(last, now, REPORT.is_file())
    print('Recording a health check.' if record else 'Recent activity. No maintenance commit needed.')
    report = {
        'checked_at': datetime.fromtimestamp(now, timezone.utc).isoformat(),
        'checked_commit': sha,
        'sync_workflow': 'active',
        'files': files,
        'run': f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}",
    }
    contents = json.dumps(report, indent=2) + '\n'
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as summary:
        summary.write('### Academic profile health\n\n```json\n' + contents + '```\n')
    if record:
        REPORT.write_text(contents, encoding='utf-8')


if __name__ == '__main__':
    main()
