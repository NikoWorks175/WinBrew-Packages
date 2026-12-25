# WinBrew Packages

The official community package catalog for [WinBrew](https://github.com/NikoWorks175/WinBrew), a Windows package manager written in Go.

## Repository layout

~~~text
index.json
packages/
  package-id.json
schema/
  package.schema.json
~~~

The index lists every package available to the client. Each entry points to a manifest at packages/<id>.json.

## Manifest requirements

Each manifest must provide a unique lowercase package ID, name, version, description, homepage, supported architecture, HTTPS installer URL, and SHA-256 checksum.

Supported installer types:

- zip: extracted into WinBrew's managed application directory and removed on uninstall.
- exe: run with publisher-documented silent arguments; an uninstaller definition is required for removal.

## Security

Use official publisher download sources. Do not submit shortened URLs, unofficial mirrors, guessed checksums, or installers without a verifiable source. A SHA-256 checksum confirms file integrity relative to the manifest; it does not independently prove that software is trustworthy.

## Adding a package

1. Create packages/<id>.json.
2. Add the package ID and display name to index.json.
3. Validate the JSON and checksum.
4. Open a pull request with the official download source and installation details.

The catalog starts empty. Packages are added only after their download source, checksum, installation behavior, and uninstall behavior have been verified.
