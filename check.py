import json
from pathlib import Path

resource = json.loads(Path("manifest.json").read_text())
spec = resource["spec"]
pod = spec["template"]["spec"]
container = pod["containers"][0]
assert pod["automountServiceAccountToken"] is False
assert container["securityContext"]["readOnlyRootFilesystem"]
assert pod["securityContext"]["runAsNonRoot"]
assert resource["kind"] == "Job"
assert pod["restartPolicy"] == "Never"
assert 0 < spec["backoffLimit"] <= 3
assert 0 < spec["activeDeadlineSeconds"] < spec["ttlSecondsAfterFinished"]
