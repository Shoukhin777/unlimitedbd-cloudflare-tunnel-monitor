# UnlimitedBD Cloudflare Tunnel Monitor

Created and owned by Shoukhin.

Read one explicitly authorized Cloudflare Tunnel status and normalize it without relying on the retired embedded connections field.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the fixture. For an approved tunnel use --live with a JSON file containing account_id and tunnel_id and a narrowly scoped CLOUDFLARE_API_TOKEN. This monitor uses only the tunnel status field and does not depend on embedded connections, removed in October 2026.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Fixture Cloudflare API response or explicit account/tunnel IDs and read-only Cloudflare API token in environment.

Output: Tunnel status, deletion indicator and conservative readiness assessment.

Limitations: Fixed GET to official Cloudflare API. No tunnel creation, token acquisition, connector mutations or origin reachability proof. A healthy tunnel does not prove end-to-end application health.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Cloudflare #Tunnel #ZeroTrust #Monitoring #Api #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
