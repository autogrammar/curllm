# CURLLM-PACKAGE-001: Runtime files differ between the wheel and the working tree

## Error DSL

```log-error-dsl
{"category":"RUNTIME","causes":["Package discovery omitted a source package or its runtime data.","A stale build directory contributed extra files.","The wheel and checkout come from different revisions."],"code":"CURLLM-PACKAGE-001","doNot":["Do not publish a wheel that failed verification or remove expected files to silence the check."],"meaning":"The wheel contains missing, unexpected or modified runtime files. Installing it may break imports or produce inconsistent results.","owner":"service:autogrammar.curllm","relatedEventTypes":["validation_failed"],"remediation":["Compare the reported paths with git ls-files and the package discovery rules in pyproject.toml.","Rebuild from the intended clean checkout and check the new wheel before publication."],"schema":"wellmanifest.logs/error/v1","severity":"ERROR","title":"Runtime files differ between the wheel and the working tree","verification":["python -m build --wheel","python operations/check_wheel.py dist/*.whl"],"version":1}
```

## Situation

The checker reports `missing`, `unexpected` or `changed` before exiting with `failed distribution parity`.

## Meaning

The wheel contains missing, unexpected or modified runtime files. Installing it may break imports or produce inconsistent results.

## Safe resolution

- Compare the reported paths with git ls-files and the package discovery rules in pyproject.toml.
- Rebuild from the intended clean checkout and check the new wheel before publication.

## Verification

```sh
python -m build --wheel
python operations/check_wheel.py dist/*.whl
```

Each wheel must report a verified file count and exit successfully.

## Do not

Do not publish a wheel that failed verification or remove expected files to silence the check.

## Related events

Record `validation_failed` for the failed build check.
