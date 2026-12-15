# Header Check

Fetch one HTTPS page and report whether common browser security headers appear in its response. It performs one ordinary GET request and follows standard redirects.

```sh
python header_check.py https://example.com
```

Only inspect public sites you own or are authorized to assess. Header presence alone does not prove that a site is secure; policy values need context-specific review.
