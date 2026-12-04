---
title: "Image release notes: workbench-container-slim-2606 | Gemini Enterprise Agent Platform Workbench"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container-slim-2606?hl=zh-cn
---

This page documents image releases for the `workbench-container-slim-2606` image family
(slim and Python 3.12) of Agent Platform Workbench. Each entry lists the image
version that was released and the changes it contains.

For the versioning scheme and lifecycle dates, see
[Image versioning and lifecycle](../image-versioning.md).
For product-level updates that aren't specific to an image, see
[Agent Platform Workbench release notes](../../release-notes.md).

You can see the latest product updates for all of Google Cloud on the
 [Google Cloud](https://docs.cloud.google.com/release-notes) page, browse and filter all release notes in the
 [Google Cloud console](https://console.cloud.google.com/release-notes),
 or programmatically access release notes in
 [BigQuery](https://console.cloud.google.com/bigquery?p=bigquery-public-data&d=google_cloud_release_notes&t=release_notes&page=table).

## November 16, 2026

Change

### 20261115.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Change

JupyterLab extension settings are now prepared when the image is built, so Workbench instances that use an unmodified container image with JupyterLab 4 (the default) restart faster.

## November 02, 2026

Change

### 20261101.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Security

Upgraded the container host to the latest Container-Optimized OS LTS release, rebasing onto the newest operating system, Go, and containerd security fixes.

Security

Updated the CA certificate configuration.

## October 26, 2026

Change

### 20261025.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Security

Updated certifi, pip, and conda ca-certificates to the latest versions.

## October 19, 2026

Change

### 20261018.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an issue where Jupyter Server terminal configuration could overwrite the Dataproc plugin server extension setting or fail to apply the terminal disable setting on container startup.

## October 12, 2026

Change

### 20261011.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an issue where gcloud and gsutil failed to load with an AttributeError in OpenSSL.crypto due to a version mismatch between pyOpenSSL and cryptography.

## October 05, 2026

Change

### 20261004.00_p0 Release

Change

Installed latest packages from upstream dependencies.

## September 28, 2026

Change

### 20260927.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Security

Bulk security patch remediating Critical and High-severity CVEs in the Workbench custom container images.

## September 21, 2026

Change

### 20260920.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Feature

JupyterLab now forwards client-side logs (console errors, uncaught exceptions, unhandled promise rejections, and failed network requests) to the instance backend, where they surface in Cloud Logging for easier debugging.

## September 13, 2026

Change

### 20260911.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed the %%bigquery notebook cell magic, which returned an error instead of query results in JupyterLab 4.

## August 30, 2026

Change

### 20260830-2330-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 23, 2026

Change

### 20260823-2330-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 16, 2026

Change

### 20260816-2330-rc0 Release

Security

Updated the bundled Ruby gems rexml and net-imap to patched versions, addressing known vulnerabilities.

Security

Updated aiohttp, joblib and cryptography to patched versions, addressing known vulnerabilities including CVE-2022-21797 and CVE-2025-69223.

Change

Installed latest packages from upstream dependencies.

## August 09, 2026

Change

Installed latest packages from upstream dependencies.

Change

### 20260809-2330-rc0 Release

## August 02, 2026

Change

### 20260802-2330-rc0 Release

Fixed

Fixed issue with JupyterLab UI silently reverting file changes and interrupting kernels due to Gemini CLI's auto reload extension.

Change

The JupyterLab last-active and auto-reload extensions are now enabled only when Gemini CLI is configured, preventing them from affecting the native JupyterLab UI otherwise.

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an error that could prevent creating new `micromamba` environments at runtime due to package cache permissions.

## June 30, 2026

Feature

**Python 3.12 base containers for Agent Platform Workbench custom containers**

You can build [custom containers](../create-custom-container.md)
for Agent Platform Workbench instances using Python 3.12 base containers, in addition
to the default Python 3.10 base containers. The Python 3.12 standard and slim
base containers are available at the following URIs:

- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`
- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`
