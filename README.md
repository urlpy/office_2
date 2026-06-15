# office_2

Office 2021 deployment configuration.

## Configuration

Edit `office/config.yaml` to modify the deployment — shared settings (language,
excluded apps) are defined once and applied to all products automatically.

Run the generator to produce the XML consumed by the Office Deployment Tool:

```bash
pip install pyyaml
python office/generate_config.py
```

This outputs `office/Configuration.xml`.