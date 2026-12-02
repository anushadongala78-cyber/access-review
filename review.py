"""Report differences between a synthetic entitlement export and role policy."""

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path
import sys


def review(policy, lines):
    if not isinstance(policy, dict) or not policy or any(
        not role.strip() or not isinstance(permissions, list) or
        any(not isinstance(permission, str) or not permission.strip() for permission in permissions)
        for role, permissions in policy.items()
    ):
        raise ValueError('expected a nonempty policy mapping roles to lists of permission names')
    reader = csv.DictReader(lines, strict=True)
    required = {'account', 'role', 'permission'}
    if not reader.fieldnames or set(reader.fieldnames) != required or len(reader.fieldnames) != len(required):
        raise ValueError('expected account, role, and permission columns')
    assignments = defaultdict(set)
    roles_by_account = {}
    empty_accounts = set()
    for row in reader:
        if None in row or any(value is None for value in row.values()):
            raise ValueError(f'line {reader.line_num}: unexpected column count')
        account, role, permission = (row[key].strip() for key in ('account', 'role', 'permission'))
        if not account or not role or roles_by_account.get(account, role) != role:
            raise ValueError(f'line {reader.line_num}: expected one consistent role per account')
        roles_by_account[account] = role
        if (permission and account in empty_accounts) or (not permission and assignments[account]):
            raise ValueError(f'line {reader.line_num}: empty row conflicts with a permission assignment')
        if permission:
            assignments[account].add(permission)
        else:
            empty_accounts.add(account)
    findings = []
    for account, role in sorted(roles_by_account.items()):
        if role not in policy:
            findings.append({'account': account, 'role': role, 'status': 'unknown_role'})
            continue
        expected = set(policy[role])
        actual = assignments[account]
        findings.extend({'account': account, 'permission': p, 'status': 'extra'} for p in sorted(actual - expected))
        findings.extend({'account': account, 'permission': p, 'status': 'missing'} for p in sorted(expected - actual))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('policy', type=Path)
    parser.add_argument('assignments', type=Path)
    args = parser.parse_args()
    try:
        policy = json.loads(args.policy.read_text(encoding='utf-8-sig'))
        with args.assignments.open(encoding='utf-8-sig', newline='') as export:
            findings = review(policy, export)
    except (OSError, ValueError, csv.Error) as error:
        print(f'access-review: {error}', file=sys.stderr)
        return 2
    print(json.dumps({'findings': findings}, indent=2))
    return int(bool(findings))


if __name__ == '__main__':
    sys.exit(main())
