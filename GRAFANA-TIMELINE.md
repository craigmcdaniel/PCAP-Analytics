# OSIRIS Investigation Timeline

The provisioned **OSIRIS Investigation Timeline** dashboard uses the existing
THOTH Historical Infinity datasource. It reads the same completed, normalized
capture artifacts that OSIRIS writes. The historical service mounts the
capture data read-only.

## Using the dashboard

1. Select a completed capture in the capture table to open its time range.
2. Narrow the range with Grafana's time picker.
3. Select a point in the overview or seconds chart using its **Inspect this
   second** data link.
4. Review the selected UTC second, matching HTTP transaction summaries and
   frame metadata on the same page.

The overview groups long ranges into at most 500 buckets. A bucket selects its
first occupied second. The seconds chart covers up to 15 seconds on either
side of the selection. Frame and HTTP tables each return up to 500 rows.
The dashboard exposes normalized metadata only.

## Services and provisioning

The dashboard is in `grafana/osiris-dashboards/osiris-timeline.json`. The
OSIRIS file provisioner loads it into its own `osiris` folder. Rebuild the
historical image from `Dockerfile.historical` to add the explorer routes.
The processor image also needs the updated processor sources for Explorer
routes. Both services must use the same data root. The historical service
must be reachable as `http://historical:9191` from Grafana.

The read-only routes are `/explorer/overview`, `/explorer/seconds`,
`/explorer/point`, `/explorer/http` and `/explorer/frames`. Each accepts
`capture_id`, `from_ms`, `to_ms` and `point_ms`. Times are UTC epoch
milliseconds. A zero or out-of-window point selects the first occupied
second. Empty windows return no rows.

The dashboard requires the Infinity datasource and its GET query settings.
The historical service and Grafana are provisioned separately from the
Serenity Explorer interface.
