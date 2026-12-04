---
title: "Image release notes: workbench-container-slim | Gemini Enterprise Agent Platform Workbench"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container-slim?hl=zh-cn
---

This page documents image releases for the `workbench-container-slim` image family
(slim and Python 3.10) of Agent Platform Workbench. Each entry lists the image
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

## November 30, 2026

Deprecated

### End of support: December 15, 2026

The `workbench-container-slim` (Python 3.10) custom container
base image family will reach end of support on December 15, 2026.
After this date, it will stop receiving new image versions,
security updates (CVEs), and bug fixes.

Existing instances will continue to run, and previously published
`workbench-container-slim` image tags will remain available in
Artifact Registry. You can still build custom containers from
an existing image tag, though doing so isn't recommended because
those images won't receive future security or bug fixes.

To continue receiving security updates and bug fixes, update your
derivative container's `FROM` statement to an actively supported
base image family—such as `workbench-container-slim-2606`
(Python 3.12)—and rebuild your custom container. For more
information, see [Image versioning and lifecycle](../image-versioning.md).

## November 15, 2026

Change

### 20261115-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Change

JupyterLab extension settings are now prepared when the image is built, so Workbench instances that use an unmodified container image with JupyterLab 4 (the default) restart faster.

## November 01, 2026

Change

### 20261101-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Security

Updated the CA certificate configuration.

Security

Upgraded the container host to the latest Container-Optimized OS LTS release, rebasing onto the newest operating system, Go, and containerd security fixes.

## October 25, 2026

Change

### 20261025-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Security

Updated certifi, pip, and conda ca-certificates to the latest versions.

Fixed

Fixed an issue where Jupyter Server terminal configuration could overwrite the Dataproc plugin server extension setting or fail to apply the terminal disable setting on container startup.

Security

Addressed multiple reported security vulnerabilities in bundled packages.

## October 13, 2026

Change

### 20261013-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

## October 11, 2026

Change

### 20261011-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an issue where gcloud and gsutil failed to load with an AttributeError in OpenSSL.crypto due to a version mismatch between pyOpenSSL and cryptography.

## October 04, 2026

Change

### 20261004-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Security

Bulk security patch remediating Critical and High-severity CVEs in the Agent Platform Workbench custom container images.

## September 27, 2026

Change

### 20260927-1408-rc0 Release

Change

Installed latest packages from upstream dependencies.

## September 18, 2026

Change

### 20260918-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Feature

JupyterLab now forwards client-side logs (console errors, uncaught exceptions, unhandled promise rejections, and failed network requests) to the instance backend, where they surface in Cloud Logging for easier debugging.

## September 13, 2026

Change

### 20260913-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an issue where the `notebook-disable-nbconvert` metadata flag was ignored in custom containers.

Fixed

Fixed the %%bigquery notebook cell magic, which returned an error instead of query results in JupyterLab 4.

## August 30, 2026

Change

### 20260830-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 23, 2026

Change

### 20260823-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 16, 2026

Change

### 20260816-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 09, 2026

Change

### 20260809-2230-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 02, 2026

Change

### 20260802-2230-rc0 Release

Fixed

Fixed issue with JupyterLab UI silently reverting file changes and interrupting kernels due to Gemini CLI's auto reload extension.

Change

The JupyterLab last-active and auto-reload extensions are now enabled only when Gemini CLI is configured, preventing them from affecting the native JupyterLab UI otherwise.

Change

Installed latest packages from upstream dependencies.
