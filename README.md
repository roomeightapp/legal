# Room8 Legal

This repository owns the TestFlight beta disclosures. Review them again before the public App Store launch.

| Source | Canonical address |
| --- | --- |
| [Terms of Service](terms.md) | https://roomeightapp.com/terms/ |
| [Privacy Policy](privacy.md) | https://roomeightapp.com/privacy/ |
| [Usage Analytics](usage-analytics.md) | https://roomeightapp.com/usage-analytics/ |

The Jekyll mirror at https://roomeightapp.github.io/legal/ keeps its own asset paths and navigation. Each document uses its public website address for canonical and Open Graph metadata.

## Release checks

From this directory with the sibling website and mobile repositories available, run the following checks. The website renderer uses the dependency pinned in its `scripts/requirements.txt`.

```sh
python3 _checks/document_links.py
python3 ../website/scripts/build-legal.py --source . --check
(cd ../mobile && node --test tests/analytics.test.cjs)
```

If the website snapshots are stale, regenerate them in the website branch without `--check`, review the diff and rerun both document checks. Publish the reviewed website snapshots with the corresponding mobile behavior.

The release owner should record the following evidence in a private release checklist. Leave unknown settings unconfirmed until verified.

- Confirm the release build keeps usage analytics off until explicit opt-in. Older default-on preferences must require renewed consent. Saved opt-outs must survive sign-out. Check the version 2 preference marker and account boundary tests.
- Have an authorized project owner confirm the matching Mixpanel project's US region and actual retention settings for events and profiles. Record the scope, periods, review date and reviewer. This repository cannot verify those settings.
- Compare those settings with both privacy and usage analytics disclosures. Update both when a fixed period is verified. Resolve discrepancies before release.
- Confirm support ownership and rehearse the deletion process with a synthetic account in development. Record the outcome without including private identifiers or credentials in Git.

## Analytics deletion requests

1. Route requests from support@roomeightapp.com to the designated privacy owner. Track the request privately. Verify account ownership through the established support process. Never ask for a password or a verification code.
2. Confirm whether the person wants to stop collection, delete historical analytics, or both. Opt-out applies to the device. Deleting a Room8 account does not automatically delete historical Mixpanel data.
3. Resolve the verified internal account ID and any associated analytics identifiers through authorized records. If ownership or identity mapping is uncertain, escalate for review before acting.
4. Have the authorized operator submit the deletion request for the matching project and identifiers, covering historical events and profile data. Track the provider's request reference and status privately.
5. Verify completion and scope before responding. Communicate any unresolved records or limitations accurately. Escalate rejected or incomplete requests and retain only the necessary case evidence.
