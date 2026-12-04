---
title: "Image release notes: workbench-container-2606 | Gemini Enterprise Agent Platform Workbench"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-container-2606?hl=zh-cn
---

This page documents image releases for the `workbench-container-2606` image family
(Python 3.12) of Agent Platform Workbench. Each entry lists the image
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

Addressed multiple reported security vulnerabilities in bundled packages.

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

Change

The BigQuery JupyterLab plugin is now enabled independently of the Dataproc plugin: it is enabled by default and can be turned off with the new disable-bigquery instance metadata key, while disable-mixer now controls only the Dataproc plugin.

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

### 20260913.00_p0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed the %%bigquery notebook cell magic, which returned an error instead of query results in JupyterLab 4.

## August 30, 2026

Change

### 20260831.01_p0 Release

Change

Installed latest packages from upstream dependencies.

Fixed

The terminal and file browser are now more responsive when working in a Cloud Storage bucket that is mounted through the file browser. Frequent background checks for non-existent files are now cached instead of repeatedly querying Cloud Storage, which previously could make actions such as listing files or running terminal commands take several seconds.

Fixed

Cloud Storage buckets that you mount through the file browser are now automatically re-mounted after the instance is restarted or is stopped and started. Previously the mounted folder could be left behind as an empty, unusable directory that had to be manually removed and re-mounted.

Change

The obsolete
google-cloud-sdk transitional package is no longer installed. The Google Cloud
CLI itself is unchanged; it was already provided by the google-cloud-cli
package.

## August 23, 2026

Change

### 20260823-2330-rc0 Release

Change

Installed latest packages from upstream dependencies.

## August 16, 2026

Change

### 20260816-2330-rc0 Release

Change

Updated the CUDA base image from 12.8.1 to 12.9.2 (CUDA 12.9, cuDNN 9.10). This is a minor CUDA 12 update, binary compatible with the previous image, and also addresses known vulnerabilities in a bundled NVIDIA profiler component.

Security

Updated the bundled Ruby gems rexml and net-imap to patched versions, addressing known vulnerabilities.

Deprecated

Removed the JupyterLab 3 environment from the Python 3.12 custom container; JupyterLab 4 is now the only JupyterLab environment and is always used. The Python 3.10 images are unaffected.

Security

Updated aiohttp, joblib and cryptography to patched versions, addressing known vulnerabilities including CVE-2022-21797 and CVE-2025-69223.

Change

Installed latest packages from upstream dependencies.

## August 09, 2026

Change

Installed latest packages from upstream dependencies.

Change

### 20260809-2330-rc0 Release

Fixed

Fixed the Git panel's grayed out buttons which were disabled due to an issue with the Jupyter Lab's Git plugin introduced in version 0.54.0.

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

## July 13, 2026

Feature

**Secure Boot is compatible with GPUs**

You can now enable Secure Boot on Agent Platform Workbench instances that have a
GPU attached. Secure Boot with GPUs is supported on the `workbench-instances-2603`
VM image and the `workbench-container-2606` custom container, which include a
Secure Boot-signed NVIDIA GPU driver so the driver loads under Secure Boot. For
more information, see [Create an instance](../create.md).

## June 30, 2026

Feature

**Python 3.12 base containers for Agent Platform Workbench custom containers**

You can build [custom containers](../create-custom-container.md)
for Agent Platform Workbench instances using Python 3.12 base containers, in addition
to the default Python 3.10 base containers. The Python 3.12 standard and slim
base containers are available at the following URIs:

- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-2606:latest`
- `us-docker.pkg.dev/workbench-images/gcr.io/workbench-container-slim-2606:latest`
