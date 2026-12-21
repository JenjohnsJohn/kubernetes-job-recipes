# kubernetes-job-recipes

Bound retries and runtime for a disposable Kubernetes Job.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python check.py
```

## Example

Run `kubectl apply --dry-run=server -f manifest.json` against a disposable test namespace with a configured context. The sample prints checked. To rehearse failure, change the comparison to a mismatched value in a copy and use a distinct Job name. Inspect failed pod logs and correct the input before creating a fresh Job. See [Jobs](https://kubernetes.io/docs/concepts/workloads/controllers/job/).

## Limitations

CI checks manifest invariants offline. Validate image digests, namespace policies, application health and resource sizing in staging before adoption.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
