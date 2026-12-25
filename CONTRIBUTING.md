# Contributing packages

Before opening a pull request:

1. Confirm that the download URL belongs to the software publisher or its official release hosting.
2. Download the exact artifact and calculate its SHA-256 checksum.
3. Create a manifest under packages/<id>.json.
4. Add its ID and display name to index.json.
5. Check that installer arguments are documented by the publisher.
6. Confirm that uninstall behavior is accurate and does not remove user data.

Do not submit packages that rely on unofficial mirrors, URL shorteners, personal file-sharing services, or guessed checksums.

Package IDs must be lowercase and use only letters, numbers, and hyphens.
