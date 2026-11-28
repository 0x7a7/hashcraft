
# Hash Craft

A Python-based secure hash generation application.

## Features

- Text hashing
- Password hashing
- Image hashing
- File hashing
- Streaming file processing
- No file execution
- No temporary upload storage

## Supported Algorithms

1. MD5
2. SHA-1
3. SHA-256
4. SHA-512
5. PBKDF2-HMAC-SHA256



## Security

- Files are accessed in read-only mode.
- Files are never executed or rendered.
- File contents are processed in memory.
- No temporary upload copies are created.
- Original files are never modified or deleted.
- PBKDF2 uses a random salt and 600,000 iterations.
