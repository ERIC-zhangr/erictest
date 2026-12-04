---
title: "Image release notes: workbench-instances | Gemini Enterprise Agent Platform Workbench"
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/release-notes-image/workbench-instances?hl=zh-cn
---

This page documents image releases for the `workbench-instances` image family
(Debian 11) of Agent Platform Workbench. Each entry lists the image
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

The `workbench-instances` (Debian 11, Python 3.10) image family
will reach end of support on December 15, 2026. After this date,
it will stop receiving new image versions, security updates
(CVEs), and bug fixes.

Existing instances will continue to run, and previously published
`workbench-instances` images will remain available. You can still
create instances from a specific image version in this family,
though doing so isn't recommended because those images won't
receive future security or bug fixes.

To continue receiving security updates and bug fixes, create new
instances using an actively supported image family—such as
`workbench-instances-2603` (Debian 12, Python 3.12). For more
information, see [Image versioning and lifecycle](../image-versioning.md).

## November 15, 2026

Change

### M157 Release

Change

Installed latest packages from upstream dependencies.

Deprecated

Removed the
deprecated open-source inverting proxy agent image
(gcr.io/inverting-proxy/agent). Instances always run the current Agent Platform
Workbench proxy agent, and the new-proxy-agent-enabled metadata key no longer
has any effect.

## November 01, 2026

Change

### M155 Release

Change

Installed latest packages from upstream dependencies.

Security

Updated the CA certificate configuration.

Fixed

Changes to the idle shutdown timeout now take effect on running instances without a restart. Previously, an instance could still be stopped after the old timeout until it was restarted.

Fixed

Fixed an issue where temporary metadata server errors could delay idle shutdown or stop it from working until the instance was restarted.

## October 20, 2026

Change

### M154 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed dataset and table search in the BigQuery panel, which sometimes failed to return results. Root cause is due to Datacatalog API being sunsetted in favor of Dataplex API.

## October 06, 2026

Change

### M153 Release

Change

Installed latest packages from upstream dependencies.

## October 04, 2026

Change

### M152 Release

Change

Installed latest packages from upstream dependencies.

Change

The BigQuery JupyterLab plugin is now enabled independently of the Dataproc plugin: it is enabled by default and can be turned off with the new disable-bigquery instance metadata key, while disable-mixer now controls only the Dataproc plugin.

## September 27, 2026

Change

### M151 Release

Change

Installed latest packages from upstream dependencies.

Feature

JupyterLab now forwards client-side logs (console errors, uncaught exceptions, unhandled promise rejections, and failed network requests) to the instance backend, where they surface in Cloud Logging for easier debugging.

## September 14, 2026

Change

### M150 Release

Change

Installed latest packages from upstream dependencies.

## September 13, 2026

Change

### M149 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed the %%bigquery notebook cell magic, which returned an error instead of query results in JupyterLab 4.

## August 30, 2026

Change

### M148 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed an issue where a notebook's cells and their outputs could be unexpectedly erased. The automatic reload of an open notebook (which keeps it in sync with changes made to its file on disk) is now restricted to run only while the Gemini CLI is in use, so notebooks are no longer overwritten at other times.

Fixed

The terminal and file browser are now more responsive when working in a Cloud Storage bucket that is mounted through the file browser. Frequent background checks for non-existent files are now cached instead of repeatedly querying Cloud Storage, which previously could make actions such as listing files or running terminal commands take several seconds.

Fixed

Cloud Storage buckets that you mount through the file browser are now automatically re-mounted after the instance is restarted or is stopped and started. Previously the mounted folder could be left behind as an empty, unusable directory that had to be manually removed and re-mounted.

Change

Agent Platform Workbench instances internal agents now honor custom CA certificates installed on the host OS (e.g. via a custom VM image), fixing TLS certificate verification failures when Google API traffic is routed through a customer-managed proxy.

## August 23, 2026

Change

### M147 Release

Fixed

Scheduled notebook executions now report their final status when the execution user's credentials stop working part way through a run, instead of continuing until the execution timeout.

Change

Installed latest packages from upstream dependencies.

## August 16, 2026

Change

### M146 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed the Git panel's grayed out buttons, which were disabled due to an issue with the Jupyter Lab's Git plugin introduced in version 0.54.0.

## July 30, 2026

Change

### M145 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed the JupyterLab Git extension's Pull and Push buttons being disabled by pinning `jupyterlab-git` to 0.53.0.

Fixed

Fixed an error that could prevent creating new `micromamba` environments at runtime due to package cache permissions.

Fixed

Workbench internal agents now trust custom and enterprise CA certificates installed on the host operating system, fixing TLS certificate verification failures for connections routed through the instance proxy.

Fixed

Files created by the post-startup script are now owned by the `jupyter` user, and `git safe.directory` is configured so that root-owned repositories continue to work.

Fixed

Fixed issue with JupyterLab UI silently reverting file changes and interrupting kernels due to Gemini CLI's auto reload extension.

Change

The JupyterLab last-active and auto-reload extensions are now enabled only when Gemini CLI is configured, preventing them from affecting the native JupyterLab UI otherwise.

## July 13, 2026

Change

### M144 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed a race condition that could cause JupyterLab to be unreachable (HTTP 524) on GPU instances.

## June 23, 2026

Change

### M143 Release

Change

Installed latest packages from upstream dependencies.

## May 28, 2026

Change

### M142 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed pip availability in the base environment.

Change

Hardened JupyterLab authentication configuration.

## April 20, 2026

Change

### M141 Release

Change

Installed latest packages from upstream dependencies.

Fixed

Fixed intermittent connectivity failures caused by proxy TLS certificate rotation.

Change

The post-startup script now re-runs after an instance auto-upgrade.

## March 30, 2026

Change

### M140 Release

Change

**Gemini CLI Update**: Minor updates to Gemini CLI's dependencies.

## January 29, 2026

Change

### M139 Release

Change

Removed a startup script dependency on `gs://dl-platform-public-configs`.

## January 14, 2026

Change

### M138 Release

Fixed

Fixed an issue where daemon processes launched by post-startup scripts, such as
gcsfuse mounts, did not persist after the script finished executing.

## December 10, 2025

Change

### M137 Release

Fixed

Patched an issue where `sudo` prompts for a password when a custom Jupyter user
name is specified.

## November 21, 2025

Change

### M136 Release

Fixed

Patched an issue where image outputs aren't displayed properly.

## November 17, 2025

Change

### M135 Release

Fixed

Patched an issue where user-triggered OS shutdowns aren't reported to the
Notebooks API.

## October 09, 2025

Change

### M134 Release

Fixed

Patched a regression with custom notebook metrics reporting (for example,
`jupyterlab_kernels` and `docker_status metrics`).

Change

Updated the Dataproc JupyterLab plugin (`dataproc-jupyter-plugin`) to version
0.1.92.

Change

When using Google Cloud CLI commands, the `project` and `region` properties are
preset.

## September 17, 2025

Change

### M133 Release

Fixed

Patched an incompatibility with the Dataproc JupyterLab plugin
(`dataproc-jupyter-plugin`) and instances with end-user credentials enabled.

## August 29, 2025

Change

### M132 Release

Change

The new scheduler Jupyter plugin (`scheduler-jupyter-plugin`) is now
preinstalled in the Jupyterlab 4 environment, with support for both the Cloud
Composer and Vertex AI notebook schedulers.

Change

Updated the Dataproc JupyterLab plugin (`dataproc-jupyter-plugin`) to version
0.1.90.

Fixed

Patched bugs related to the managed end user credentials feature (Preview),
resolving an incompatibility with listing Dataproc remote kernels.

Fixed

Patched a bug that caused instances with disabled proxy access to get stuck in
provisioning.

Change

Removed the archived Debian 11 backports repository, resolving an issue with
running `apt update` within the instance.

## July 10, 2025

Change

### M131 Release

Change

Updated the Dataproc JupyterLab plugin to version 0.1.89.

## June 26, 2025

Change

### M130 Release

Change

Updated the Dataproc JupyterLab plugin to version 0.1.87.

Feature

Added the BigQuery JupyterLab plugin, version 0.0.1.

Change

The `GOOGLE_CLOUD_REGION` environment variable is now set by default.

## April 16, 2025

Change

### M129 Release

Change

Updated the Dataproc JupyterLab plugin to version 0.1.85.

## March 12, 2025

Change

### M128 Release

Change

Miscellaneous package updates.

## January 16, 2025

Change

### M127 Release

Fixed

Fixed an issue related to ownership of the home directory when using authorized
ssh keys.

## November 20, 2024

Change

### M126 Release

Feature

[Preview](https://cloud.google.com/products#product-launch-stages): JupyterLab
4+ is available on new Vertex AI Workbench instances. To try it, select
JupyterLab 4 when you [create your instance](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create#create).

Change

Upgraded JupyterLab to 3.6.8.

## September 26, 2024

Change

### M125 Release

Feature

`bigframes` 1.9.0 is now available in all environments except TensorFlow.

Fixed

Fixed a regression introduced in M124 where Conda was getting downgraded to an
older version.

Fixed

Patched a vulnerability with `adm` and `docker` permissions when the instance's
root access isn't enabled.

## August 08, 2024

Change

### M124 Release

Fixed

Fixed a bug that prevented kernels from appearing when the Cloud Resource
Manager API is turned off and Dataproc is enabled.

Change

Spark notebooks on Dataproc: The Serverless Spark runtime template creation
screen now has an easy-to-use UI for configuring resource allocation,
autoscaling, and GPU settings.

## July 16, 2024

Change

### M123 Release

Fixed

Fixed a bug that caused conflicting permissions with the Jupyter user and
google-sudoers.

## June 21, 2024

Change

### M122 Release

Change

Updated Nvidia drivers to version 550.90.07 to fix vulnerabilities.

## May 17, 2024

Change

### M121 Release

Change

Updated Nvidia drivers to 550.54.15 to fix an issue where Nvidia drivers failed
to install on startup after Debian 11 images upgraded kernel to
`linux-image-5.10.0-29-cloud-amd64`.

Change

The `linux-headers-cloud-amd64` metapackage is now installed for faster driver
recompiling on kernel upgrades.

## April 25, 2024

Change

### M120 Release

Fixed

Minor bug fixes for the `libcurl` package.

## March 18, 2024

Change

### M118 Release

Change

Updated Nvidia drivers to R535.

## February 28, 2024

Change

### M117 Release

Change

Removed the Cloud Storage browser in the left side pane in favor of the existing
**Mount shared storage** button.

## January 19, 2024

Change

### M115 Release

Feature

Added support for `venv` kernels.

## November 16, 2023

Change

### M113 Release

Feature

Added the Dataproc JupyterLab plugin to Vertex AI Workbench instances. To get
started, see [Create a Dataproc-enabled instance](https://docs.cloud.google.com/vertex-ai/docs/workbench/instances/create-dataproc-enabled).

Change

When using an instance's Google Cloud CLI, `gcloud config` is preset with the
following defaults: * `project` is set to your instance's project. * Your
compute region is set to your instance's region. * Your Dataproc region is set
to your instance's region.

Fixed

Fixed an issue that prevented Dataproc kernels from working.

Fixed

Fixed a CORS (cross-origin resource sharing) error.

## September 14, 2023

Change

### M111 Release

Change

Miscellaneous software updates.
