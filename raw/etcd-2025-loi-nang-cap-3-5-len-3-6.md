---
title: "Follow Up - Preventing Upgrade Failures from etcd v3.5 to v3.6"
company: "etcd (CNCF)"
year: 2025
url: https://etcd.io/blog/2025/upgrade_from_3.5_to_3.6_issue_followup/
fulltext: true
---
# Follow Up - Preventing Upgrade Failures from etcd v3.5 to v3.6

We have identified and fixed an additional scenario that may cause upgrade failures when
moving from etcd v3.5 to v3.6. This post contains details, the fix, and additional workarounds.
Please refer to issue [20793](https://github.com/etcd-io/etcd/issues/20793) to get detailed technical information.

## Issue

In a previous post — [How to Prevent a Common Failure when Upgrading etcd v3.5 to v3.6](https://etcd.io/blog/2025/upgrade_from_3.5_to_3.6_issue/) — we
described an upgrade issue affecting etcd versions in v3.5.1-v3.5.19. That issue was addressed in
v3.5.20. However, a follow-up investigation revealed that the original fix did not cover all scenarios.

Specifically, during rolling replacement upgrades (such as those performed by Cluster API when upgrading Kubernetes control planes), a new learner may receive a snapshot from an older member (≤ v3.5.19) containing incorrect membership data. This inconsistency does not affect clusters still on v3.5 – where v2store remains authoritative – but can cause upgrade failures when moving to v3.6, as a new learner may again receive a snapshot with incorrect membership data and v3store becomes the source of truth.

## Solution

This additional scenario has been addressed in etcd v3.5.24 via [20797](https://github.com/etcd-io/etcd/pull/20797). All users who can
should first upgrade to etcd v3.5.24 (or a higher patch version) before upgrading to etcd v3.6;
otherwise, the upgrade may fail.

However, if you are already running v3.5.20-v3.5.23 and your cluster was freshly installed (not upgraded from an earlier version), you may safely upgrade directly to v3.6 without first moving to v3.5.24 (or a higher patch version).

## Workarounds

Upgrading directly to v3.5.24 or later is the most reliable and simplest way of avoiding the upgrade failure. However, if you cannot upgrade to v3.5.24 (or a higher patch version) for some reason, please apply one of the following workarounds before upgrading to v3.6:

Users who were running v3.5.19 or lower and upgraded to a version between v3.5.20 and v3.5.23 can do either of these two things:

- Restart all etcd members before upgrading to v3.6. A full restart triggers re-registration and corrects the incorrect membership information.
- Perform an additional upgrade to any patch version in v3.5.20 - v3.5.23. Each member will re-register its server information, automatically correcting the incorrect membership data in the additional upgrade.

Users who are still running v3.5.19 or earlier, need to first upgrade to any version between v3.5.20 and v3.5.23, and then apply one of the two workarounds above.

Users on a fresh install of v3.5.20 to v3.5.23 do not need to take any additional action.

## Acknowledgements

We would like to thank [Avinash Batukbhai](https://github.com/avinashsavaliya) from Broadcom for reporting the upgrade issue.
His report helped bring the issue to our attention so that we could investigate and resolve it upstream.


---

## Bài trước được bài này nối tiếp (https://etcd.io/blog/2025/upgrade_from_3.5_to_3.6_issue/), đính kèm để đọc cùng

# How to Prevent a Common Failure when Upgrading etcd v3.5 to v3.6

We have identified and fixed two additional upgrade issues. Please see our new blog posts Follow Up - Preventing Upgrade Failures from etcd v3.5 to v3.6 and Avoiding Zombie Cluster Members When Upgrading for details.

There is a common issue 19557 in the etcd v3.5 to v3.6 upgrade that may cause the upgrade process to fail. You can find detailed information and related discussions in the issue.

## TL; DR

Users are required to first upgrade to etcd v3.5.20 (or a higher patch version) before upgrading to etcd v3.6.0. Failure to do so may result in an unsuccessful upgrade.

## What’s the symptom?

When upgrading a multi-member etcd cluster from a version between v3.5.1 and v3.5.19 to v3.6.0,
the upgrade may fail due to the error “`membership: too many learner member in cluster`”.

## What’s the root cause?

By default, etcd allows at most one learner member; the bootstrap process will fail if there are two or more learners. Due to the issue 19557, some voting members may revert to learners when upgrading to v3.6.0, which may cause the upgrade to fail.

The root cause is that when promoting a learner, the related change is persistently stored in v2store only, not in v3store. As a result, the membership data becomes inconsistent between the v2store and v3store.

In etcd v3.5, the v2store is the source of truth for the membership data, whereas in etcd v3.6, the v3store is the source of truth. It’s exactly the reason why the issue only occurs when upgrading from v3.5 to v3.6.

## Which versions are impacted?

The issue was introduced in etcd v3.5.1 via 13348. All etcd patch versions from v3.5.1 to v3.5.19 are affected.

## Which versions contain the fix for this issue?

The issue was fixed in etcd v3.5.20 via 19563. **Therefore, users are required to first upgrade to
etcd v3.5.20 (or a higher patch version) before upgrading to etcd v3.6.0; otherwise, the
upgrade may fail.**

## What if users do not follow the guide?

What happens if users still upgrade directly from etcd v3.5.1-v3.5.19 to v3.6.0?

If the etcd cluster isn’t affected by the issue, no members will revert to learners during the upgrade. In this case, the upgrade will succeed without any problems.

If the etcd cluster has already been affected by the issue, there are two possible outcomes:

- If two or more members revert to learners during the upgrade, the upgrade will fail. In that case, users will have to roll back and first upgrade to etcd v3.5.20 (or a higher version) before attempting to upgrade to v3.6.0 again.
- If only one member reverts to a learner during the upgrade, the upgrade will still succeed. However, the issue is that a voting member reverts to a learner, which may confuse users and also affect the cluster’s quorum. We addressed this issue in etcd v3.6.0-rc.3 via 19636 by automatically promoting the learner to a voting member during bootstrap.

## How did we prevent this from happening again?

etcd has some end-to-end (e2e) upgrade test cases, but did not detect this issue. Instead, it was discovered in Kubernetes’ workflow test. To address this gap, we added a similar e2e test via 19634, which was also backported to release-3.6 via 19662.
