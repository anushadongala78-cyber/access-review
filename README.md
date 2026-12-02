# Access Review

Compare synthetic application entitlements with a role-to-permission reference. The CLI reports assigned permissions that need review, expected permissions that are missing, and unknown roles. It runs locally and changes no access.

```sh
python review.py examples/roles.json examples/accounts.csv
python -B -m unittest discover -v
```

The policy is a JSON object mapping role names to lists of permission names. The export has `account`, `role`, and `permission` columns, with one row per assignment. A blank permission represents an account with no assignments. Exit status `1` means findings are present, `2` means the input is invalid, and `0` means it matches. A reviewer should check approved exceptions and current job duties before deciding how to handle a finding.

See [Entitlement review](docs/entitlement-review-playbook.md).
