# Security Notes

## Configuration Keys (NOT secrets)

The `PIDKEY` values in `office/Configuration.xml` are **Microsoft's publicly documented Generic Volume License Keys (GVLKs)** for KMS client activation. They are published by Microsoft at:

https://learn.microsoft.com/en-us/deployoffice/vlactivation/gvlks

These keys tell Office to use KMS-based activation against your organization's KMS server. They do **not** activate Office on their own and are **not** confidential.

| Product | GVLK |
|---------|------|
| Office LTSC Professional Plus 2021 | `FXYTK-NJJ8C-GB6DW-3DYQT-6F7TH` |
| Visio LTSC Professional 2021 | `KNH8D-FGHT4-T8RK3-CTDYJ-K2HT4` |
| Project Professional 2021 | `FTNWT-C6WBT-8HMGF-K9PRX-QV9H8` |

## Binary Integrity Verification

The `office/setup.exe` is the Microsoft Office Deployment Tool (ODT). Verify its integrity with:

```
sha256sum office/setup.exe
```

Expected hash:
```
22fc10ddbab93122fcae58cf5d8fef9724c3a7375c29c9c340d2de5682fab49c
```

For maximum assurance, download the ODT directly from Microsoft:
https://www.microsoft.com/en-us/download/details.aspx?id=49117

## Reporting Security Issues

If you discover a security concern in this repository, please open an issue or contact the maintainer directly.
