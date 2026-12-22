# Garlapati Siddu — engineering portfolio

This repository retains the original 3D portfolio source. The new `portfolio-site/` directory is a lightweight, accessible static portfolio intended for recruiters on mobile or desktop. It uses no JavaScript, external media, database, or API key. Its project descriptions distinguish code, campus pilots, test evidence and synthetic demonstrations from live public deployments.

## Verify

```sh
python3 tests/check_portfolio.py
```

## Publish to GitHub Pages

In the repository's Settings → Pages, choose **GitHub Actions**. Run the **Deploy accessible portfolio** workflow on the default `master` branch. The workflow publishes only `portfolio-site`, not the legacy 3D assets, and reports the verified URL after successful deployment.

The original 3D portfolio remains unchanged in the repository. Its legacy media and claims require separate review before public hosting.
