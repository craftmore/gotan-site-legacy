# Production cutover: 3.0.0 + PostgreSQL 17

**Executed 2026-10-09 15:01 CEST.** Prod runs task-def `website-prd-default:48` (3.0.0 image `ci-ad95a88…`, DB on `website-shared-pg17`). Visible outage 15:01:38–15:03:23. 7 migrations applied, `update_index` rebuilt 1985 objects. Rollback target `website-prd-default:47` (old image, untouched PG14 `website-shared`). PG14 snapshot `pre-3-0-0-pg17-cutover-20261009`.

What differed from the plan below: a single task-def revision carried both the new image and the PG17 host, so no scale-to-0 and no Bitbucket deploy were needed; the Wagtail admin lives at `/cms/` (not `/admin/`); `update_index` was run locally with `.tox/unit/bin/python manage.py update_index` and `DJANGO_CONFIGURATION=BaseDevelopment`.

Target state: `website-prd` runs the 3.0.0 image (Django 6.0 / Wagtail 7.4 / Py 3.14) against
`website_prd` on `website-shared-pg17` (PostgreSQL 17.11). The PG14 instance `website-shared`
is left untouched as the rollback target.

All commands assume `AWS_PROFILE=go-tan AWS_REGION=eu-west-1`, `psql`/`pg_dump`/`pg_restore` 17
installed locally, and `$PG14_URL` / `$PG17_URL` set to the `website_prd` connection strings
(same user/password, only the host differs). Take them from the live task definition:

    aws ecs describe-task-definition --task-definition website-prd-default:47 \
      --query 'taskDefinition.containerDefinitions[0].environment[?name==`DATABASE_URL`].value|[0]' --output text

## Phase 0: preparation (no downtime)

1. Commit the `bitbucket-pipelines.yml` change (CI postgres 14 -> 17). Merge
   `feature/dependency-upgrade-2026` into `master`. Master pipeline builds `website-default:ci-<master-sha>`.
2. Deploy to acc from the master build (manual stage), verify acc.
3. Open the PG17 instance for the local copy (both RDS instances share `sg-04128ca88309bbf72`):

       aws ec2 authorize-security-group-ingress --group-id sg-04128ca88309bbf72 \
         --ip-permissions 'IpProtocol=tcp,FromPort=5432,ToPort=5432,IpRanges=[{CidrIp=<your-ip>/32,Description="temp pg17 cutover"}]'
       aws rds modify-db-instance --db-instance-identifier website-shared-pg17 --publicly-accessible --apply-immediately
       # wait until: aws rds describe-db-instances --db-instance-identifier website-shared-pg17 \
       #   --query 'DBInstances[0].[DBInstanceStatus,PubliclyAccessible]' => available True

4. Dry-run the copy (see "Copy procedure") into the stale `website_prd` on PG17. Records timing and
   proves credentials. Repeat it in Phase 1.
5. Tell the CMS editors when the edit freeze starts.
6. Manual snapshot right before the window:

       aws rds create-db-snapshot --db-instance-identifier website-shared --db-snapshot-identifier pre-3-0-0-pg17-cutover

## Copy procedure (site stays up; writes after dump start are lost)

Dry run 2026-10-09: DB 1 GB on disk, dump 4.6 MB / 14 s, DROP OWNED + restore 29 s, all 89 tables matched.

    # 1. dump from PG14 (consistent snapshot at start time)
    pg_dump "$PG14_URL" --no-owner --no-acl -Fc -f website_prd.dump

    # 2. wipe the stale target DB contents (all app objects are owned by website_prd)
    psql "$PG17_URL" -c 'DROP OWNED BY website_prd CASCADE;'

    # 3. restore
    pg_restore -d "$PG17_URL" --no-owner --no-acl --exit-on-error -j 2 website_prd.dump

    # 4. verify: every table's row count must match between source and target
    for U in "$PG14_URL" "$PG17_URL"; do
      psql "$U" -Atc "select string_agg(format('select %L, count(*) from %I', tablename, tablename), ' union all ') \
        from pg_tables where schemaname='public'" | psql "$U" -Atf - | sort > rows_$(echo $U | md5 | cut -c1-6).txt
    done; diff rows_*.txt && echo MATCH

    # 5. refresh planner stats (warnings about pg_* catalog tables are harmless)
    psql "$PG17_URL" -qc 'ANALYZE;'

## Phase 1: cutover window

1. Edit freeze announced. Site stays up.
2. Run the copy procedure (fresh dump).
3. New task definition: swap the DATABASE_URL host while keeping everything else from rev 47.

       aws ecs describe-task-definition --task-definition website-prd-default:47 --query taskDefinition \
         | jq 'del(.taskDefinitionArn,.revision,.status,.requiresAttributes,.compatibilities,.registeredAt,.registeredBy)
               | .containerDefinitions[0].environment |= map(if .name=="DATABASE_URL" then .value |= sub("website-shared\\.";"website-shared-pg17.") else . end)' \
         > /tmp/prd-taskdef.json
       aws ecs register-task-definition --cli-input-json file:///tmp/prd-taskdef.json --query 'taskDefinition.revision'
       aws ecs update-service --cluster website-prd --service website-prd-default --task-definition website-prd-default:<rev>

   This alone restarts prod on the NEW DB with the OLD image, which is fine (Django 5.1 supports PG17) but
   not what we tested. To avoid that intermediate state, scale to 0 before step 3 and back to 1 after step 4:

       aws ecs update-service --cluster website-prd --service website-prd-default --desired-count 0

4. Bitbucket: run the manual "deploy to prod" stage of the master pipeline. `ecs-deploy` copies the latest
   revision (with the PG17 host) and swaps only the image. Then:

       aws ecs update-service --cluster website-prd --service website-prd-default --desired-count 1

5. Watch startup (collectstatic + migrate run in the entrypoint):

       aws logs tail go-tan-website-prd --since 10m --follow
       aws ecs wait services-stable --cluster website-prd --services website-prd-default

6. Rebuild the search index from local against PG17:

       DATABASE_URL="$PG17_URL" DJANGO_CONFIGURATION=<same as task-def> ... manage.py update_index

7. Smoke test: https://www.go-tan.com, go-tan.eu/.fi/.fr/.no/.info, wokjekoelkastleeg.nl, /admin login,
   edit + publish a page, search, images, a form submission, cookie banner. Check logs for errors.
8. Go/no-go. After "go", release the editors. Fix forward from here.
9. Close access:

       aws rds modify-db-instance --db-instance-identifier website-shared-pg17 --no-publicly-accessible --apply-immediately
       aws ec2 revoke-security-group-ingress --group-id sg-04128ca88309bbf72 \
         --ip-permissions 'IpProtocol=tcp,FromPort=5432,ToPort=5432,IpRanges=[{CidrIp=<your-ip>/32}]'

## Rollback (before "go")

    aws ecs update-service --cluster website-prd --service website-prd-default \
      --task-definition website-prd-default:47 --desired-count 1

Old image, untouched PG14 database. About 3 minutes. Edits made on the new stack are lost.

## Phase 2: afterwards

- Keep `website-shared` (PG14) ~1 week, then final snapshot and delete.
- Tag `3.0.0` on master.
- Open: wagtail-formation release to loosen the `cryptography` pin.
