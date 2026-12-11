# OctoPy REST endpoint reference

Generated from [github/rest-api-description](https://github.com/github/rest-api-description/tree/552ac3002b35236390e0d782629261a02abdb1b1) for REST API version `2026-03-10`: **1608 operations** in **55 namespaces**. Every row is callable as `gh.<namespace>.<method>(...)`.

Rows marked *(deprecated)* are deprecated by GitHub. Each method's docstring links to its GitHub docs page.

## Namespaces

- [`gh.actions`](#actions) - 226 operations
- [`gh.activity`](#activity) - 34 operations
- [`gh.agent_automations`](#agent_automations) - 20 operations
- [`gh.agent_merge`](#agent_merge) - 3 operations
- [`gh.agent_tasks`](#agent_tasks) - 5 operations
- [`gh.agents`](#agents) - 30 operations
- [`gh.announcement_banners`](#announcement_banners) - 6 operations
- [`gh.api_insights`](#api_insights) - 9 operations
- [`gh.apps`](#apps) - 38 operations
- [`gh.billing`](#billing) - 36 operations
- [`gh.campaigns`](#campaigns) - 5 operations
- [`gh.checks`](#checks) - 12 operations
- [`gh.classroom`](#classroom) - 6 operations
- [`gh.code_quality`](#code_quality) - 4 operations
- [`gh.code_scanning`](#code_scanning) - 30 operations
- [`gh.code_security`](#code_security) - 20 operations
- [`gh.codes_of_conduct`](#codes_of_conduct) - 2 operations
- [`gh.codespaces`](#codespaces) - 48 operations
- [`gh.copilot`](#copilot) - 61 operations
- [`gh.copilot_spaces`](#copilot_spaces) - 28 operations
- [`gh.credentials`](#credentials) - 1 operations
- [`gh.dependabot`](#dependabot) - 33 operations
- [`gh.dependency_graph`](#dependency_graph) - 8 operations
- [`gh.emojis`](#emojis) - 1 operations
- [`gh.enterprise_admin`](#enterprise_admin) - 116 operations
- [`gh.enterprise_apps`](#enterprise_apps) - 9 operations
- [`gh.enterprise_team_memberships`](#enterprise_team_memberships) - 7 operations
- [`gh.enterprise_team_organizations`](#enterprise_team_organizations) - 6 operations
- [`gh.enterprise_teams`](#enterprise_teams) - 5 operations
- [`gh.gists`](#gists) - 20 operations
- [`gh.git`](#git) - 13 operations
- [`gh.gitignore`](#gitignore) - 2 operations
- [`gh.hosted_compute`](#hosted_compute) - 12 operations
- [`gh.interactions`](#interactions) - 16 operations
- [`gh.issues`](#issues) - 66 operations
- [`gh.licenses`](#licenses) - 3 operations
- [`gh.markdown`](#markdown) - 2 operations
- [`gh.meta`](#meta) - 5 operations
- [`gh.migrations`](#migrations) - 22 operations
- [`gh.oidc`](#oidc) - 8 operations
- [`gh.orgs`](#orgs) - 133 operations
- [`gh.packages`](#packages) - 27 operations
- [`gh.private_registries`](#private_registries) - 6 operations
- [`gh.projects`](#projects) - 26 operations
- [`gh.pull_request_stacks`](#pull_request_stacks) - 5 operations
- [`gh.pulls`](#pulls) - 31 operations
- [`gh.rate_limit`](#rate_limit) - 1 operations
- [`gh.reactions`](#reactions) - 15 operations
- [`gh.repos`](#repos) - 212 operations
- [`gh.scim`](#scim) - 6 operations
- [`gh.search`](#search) - 7 operations
- [`gh.secret_scanning`](#secret_scanning) - 50 operations
- [`gh.security_advisories`](#security_advisories) - 14 operations
- [`gh.teams`](#teams) - 42 operations
- [`gh.users`](#users) - 55 operations

## actions

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_custom_labels_to_self_hosted_runner_for_org` | `POST /orgs/{org}/actions/runners/{runner_id}/labels` | [Add custom labels to a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#add-custom-labels-to-a-self-hosted-runner-for-an-organization) |
| `add_custom_labels_to_self_hosted_runner_for_repo` | `POST /repos/{owner}/{repo}/actions/runners/{runner_id}/labels` | [Add custom labels to a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#add-custom-labels-to-a-self-hosted-runner-for-a-repository) |
| `add_repo_access_to_self_hosted_runner_group_in_org` | `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}` | [Add repository access to a self-hosted runner group in an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#add-repository-access-to-a-self-hosted-runner-group-in-an-organization) |
| `add_selected_repo_to_org_secret` | `PUT /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}` | [Add selected repository to an organization secret](https://docs.github.com/rest/actions/secrets#add-selected-repository-to-an-organization-secret) |
| `add_selected_repo_to_org_variable` | `PUT /orgs/{org}/actions/variables/{name}/repositories/{repository_id}` | [Add selected repository to an organization variable](https://docs.github.com/rest/actions/variables#add-selected-repository-to-an-organization-variable) |
| `add_self_hosted_runner_to_group_for_org` | `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}` | [Add a self-hosted runner to a group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#add-a-self-hosted-runner-to-a-group-for-an-organization) |
| `approve_workflow_run` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/approve` | [Approve a workflow run for a fork pull request](https://docs.github.com/rest/actions/workflow-runs#approve-a-workflow-run-for-a-fork-pull-request) |
| `cancel_workflow_run` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/cancel` | [Cancel a workflow run](https://docs.github.com/rest/actions/workflow-runs#cancel-a-workflow-run) |
| `create_enterprise_actions_policy` | `POST /enterprises/{enterprise}/actions/policies` | [Create an enterprise Actions policy](https://docs.github.com/enterprise-cloud@latest/rest/actions/policies#create-an-enterprise-actions-policy) |
| `create_environment_variable` | `POST /repos/{owner}/{repo}/environments/{environment_name}/variables` | [Create an environment variable](https://docs.github.com/rest/actions/variables#create-an-environment-variable) |
| `create_hosted_runner_for_enterprise` | `POST /enterprises/{enterprise}/actions/hosted-runners` | [Create a GitHub-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#create-a-github-hosted-runner-for-an-enterprise) |
| `create_hosted_runner_for_org` | `POST /orgs/{org}/actions/hosted-runners` | [Create a GitHub-hosted runner for an organization](https://docs.github.com/rest/actions/hosted-runners#create-a-github-hosted-runner-for-an-organization) |
| `create_or_update_environment_secret` | `PUT /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}` | [Create or update an environment secret](https://docs.github.com/rest/actions/secrets#create-or-update-an-environment-secret) |
| `create_or_update_org_secret` | `PUT /orgs/{org}/actions/secrets/{secret_name}` | [Create or update an organization secret](https://docs.github.com/rest/actions/secrets#create-or-update-an-organization-secret) |
| `create_or_update_repo_secret` | `PUT /repos/{owner}/{repo}/actions/secrets/{secret_name}` | [Create or update a repository secret](https://docs.github.com/rest/actions/secrets#create-or-update-a-repository-secret) |
| `create_org_actions_policy` | `POST /orgs/{org}/actions/policies` | [Create an organization Actions policy](https://docs.github.com/rest/actions/policies#create-an-organization-actions-policy) |
| `create_org_variable` | `POST /orgs/{org}/actions/variables` | [Create an organization variable](https://docs.github.com/rest/actions/variables#create-an-organization-variable) |
| `create_registration_token_for_org` | `POST /orgs/{org}/actions/runners/registration-token` | [Create a registration token for an organization](https://docs.github.com/rest/actions/self-hosted-runners#create-a-registration-token-for-an-organization) |
| `create_registration_token_for_repo` | `POST /repos/{owner}/{repo}/actions/runners/registration-token` | [Create a registration token for a repository](https://docs.github.com/rest/actions/self-hosted-runners#create-a-registration-token-for-a-repository) |
| `create_remove_token_for_org` | `POST /orgs/{org}/actions/runners/remove-token` | [Create a remove token for an organization](https://docs.github.com/rest/actions/self-hosted-runners#create-a-remove-token-for-an-organization) |
| `create_remove_token_for_repo` | `POST /repos/{owner}/{repo}/actions/runners/remove-token` | [Create a remove token for a repository](https://docs.github.com/rest/actions/self-hosted-runners#create-a-remove-token-for-a-repository) |
| `create_repo_actions_policy` | `POST /repos/{owner}/{repo}/actions/policies` | [Create a repository Actions policy](https://docs.github.com/rest/actions/policies#create-a-repository-actions-policy) |
| `create_repo_variable` | `POST /repos/{owner}/{repo}/actions/variables` | [Create a repository variable](https://docs.github.com/rest/actions/variables#create-a-repository-variable) |
| `create_self_hosted_runner_group_for_org` | `POST /orgs/{org}/actions/runner-groups` | [Create a self-hosted runner group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#create-a-self-hosted-runner-group-for-an-organization) |
| `create_workflow_dispatch` | `POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches` | [Create a workflow dispatch event](https://docs.github.com/rest/actions/workflows#create-a-workflow-dispatch-event) |
| `delete_actions_cache_by_id` | `DELETE /repos/{owner}/{repo}/actions/caches/{cache_id}` | [Delete a GitHub Actions cache for a repository (using a cache ID)](https://docs.github.com/rest/actions/cache#delete-a-github-actions-cache-for-a-repository-using-a-cache-id) |
| `delete_actions_cache_by_key` | `DELETE /repos/{owner}/{repo}/actions/caches` | [Delete GitHub Actions caches for a repository (using a cache key)](https://docs.github.com/rest/actions/cache#delete-github-actions-caches-for-a-repository-using-a-cache-key) |
| `delete_artifact` | `DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}` | [Delete an artifact](https://docs.github.com/rest/actions/artifacts#delete-an-artifact) |
| `delete_custom_image_from_enterprise` | `DELETE /enterprises/{enterprise}/actions/hosted-runners/images/custom/{image_definition_id}` | [Delete a custom image from the enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#delete-a-custom-image-from-the-enterprise) |
| `delete_custom_image_from_org` | `DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}` | [Delete a custom image from the organization](https://docs.github.com/rest/actions/hosted-runners#delete-a-custom-image-from-the-organization) |
| `delete_custom_image_version_from_enterprise` | `DELETE /enterprises/{enterprise}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}` | [Delete an image version of custom image from the enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#delete-an-image-version-of-custom-image-from-the-enterprise) |
| `delete_custom_image_version_from_org` | `DELETE /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}` | [Delete an image version of custom image from the organization](https://docs.github.com/rest/actions/hosted-runners#delete-an-image-version-of-custom-image-from-the-organization) |
| `delete_enterprise_actions_policy` | `DELETE /enterprises/{enterprise}/actions/policies/{policy_id}` | [Delete an enterprise Actions policy](https://docs.github.com/enterprise-cloud@latest/rest/actions/policies#delete-an-enterprise-actions-policy) |
| `delete_environment_secret` | `DELETE /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}` | [Delete an environment secret](https://docs.github.com/rest/actions/secrets#delete-an-environment-secret) |
| `delete_environment_variable` | `DELETE /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}` | [Delete an environment variable](https://docs.github.com/rest/actions/variables#delete-an-environment-variable) |
| `delete_hosted_runner_for_enterprise` | `DELETE /enterprises/{enterprise}/actions/hosted-runners/{hosted_runner_id}` | [Delete a GitHub-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#delete-a-github-hosted-runner-for-an-enterprise) |
| `delete_hosted_runner_for_org` | `DELETE /orgs/{org}/actions/hosted-runners/{hosted_runner_id}` | [Delete a GitHub-hosted runner for an organization](https://docs.github.com/rest/actions/hosted-runners#delete-a-github-hosted-runner-for-an-organization) |
| `delete_org_actions_policy` | `DELETE /orgs/{org}/actions/policies/{policy_id}` | [Delete an organization Actions policy](https://docs.github.com/rest/actions/policies#delete-an-organization-actions-policy) |
| `delete_org_secret` | `DELETE /orgs/{org}/actions/secrets/{secret_name}` | [Delete an organization secret](https://docs.github.com/rest/actions/secrets#delete-an-organization-secret) |
| `delete_org_variable` | `DELETE /orgs/{org}/actions/variables/{name}` | [Delete an organization variable](https://docs.github.com/rest/actions/variables#delete-an-organization-variable) |
| `delete_repo_actions_policy` | `DELETE /repos/{owner}/{repo}/actions/policies/{policy_id}` | [Delete a repository Actions policy](https://docs.github.com/rest/actions/policies#delete-a-repository-actions-policy) |
| `delete_repo_secret` | `DELETE /repos/{owner}/{repo}/actions/secrets/{secret_name}` | [Delete a repository secret](https://docs.github.com/rest/actions/secrets#delete-a-repository-secret) |
| `delete_repo_variable` | `DELETE /repos/{owner}/{repo}/actions/variables/{name}` | [Delete a repository variable](https://docs.github.com/rest/actions/variables#delete-a-repository-variable) |
| `delete_self_hosted_runner_from_org` | `DELETE /orgs/{org}/actions/runners/{runner_id}` | [Delete a self-hosted runner from an organization](https://docs.github.com/rest/actions/self-hosted-runners#delete-a-self-hosted-runner-from-an-organization) |
| `delete_self_hosted_runner_from_repo` | `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}` | [Delete a self-hosted runner from a repository](https://docs.github.com/rest/actions/self-hosted-runners#delete-a-self-hosted-runner-from-a-repository) |
| `delete_self_hosted_runner_group_from_org` | `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}` | [Delete a self-hosted runner group from an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#delete-a-self-hosted-runner-group-from-an-organization) |
| `delete_workflow_run` | `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}` | [Delete a workflow run](https://docs.github.com/rest/actions/workflow-runs#delete-a-workflow-run) |
| `delete_workflow_run_logs` | `DELETE /repos/{owner}/{repo}/actions/runs/{run_id}/logs` | [Delete workflow run logs](https://docs.github.com/rest/actions/workflow-runs#delete-workflow-run-logs) |
| `disable_selected_repository_github_actions_organization` | `DELETE /orgs/{org}/actions/permissions/repositories/{repository_id}` | [Disable a selected repository for GitHub Actions in an organization](https://docs.github.com/rest/actions/permissions#disable-a-selected-repository-for-github-actions-in-an-organization) |
| `disable_selected_repository_self_hosted_runners_organization` | `DELETE /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}` | [Remove a repository from the list of repositories allowed to use self-hosted runners in an organization](https://docs.github.com/rest/actions/permissions#remove-a-repository-from-the-list-of-repositories-allowed-to-use-self-hosted-runners-in-an-organization) |
| `disable_workflow` | `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/disable` | [Disable a workflow](https://docs.github.com/rest/actions/workflows#disable-a-workflow) |
| `download_artifact` | `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}/{archive_format}` | [Download an artifact](https://docs.github.com/rest/actions/artifacts#download-an-artifact) |
| `download_job_logs_for_workflow_run` | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/logs` | [Download job logs for a workflow run](https://docs.github.com/rest/actions/workflow-jobs#download-job-logs-for-a-workflow-run) |
| `download_step_logs_for_workflow_run_job` | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}/steps/{step_number}/logs` | [Download step logs for a workflow run job](https://docs.github.com/rest/actions/workflow-jobs#download-step-logs-for-a-workflow-run-job) |
| `download_workflow_run_attempt_logs` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/logs` | [Download workflow run attempt logs](https://docs.github.com/rest/actions/workflow-runs#download-workflow-run-attempt-logs) |
| `download_workflow_run_logs` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/logs` | [Download workflow run logs](https://docs.github.com/rest/actions/workflow-runs#download-workflow-run-logs) |
| `enable_selected_repository_github_actions_organization` | `PUT /orgs/{org}/actions/permissions/repositories/{repository_id}` | [Enable a selected repository for GitHub Actions in an organization](https://docs.github.com/rest/actions/permissions#enable-a-selected-repository-for-github-actions-in-an-organization) |
| `enable_selected_repository_self_hosted_runners_organization` | `PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories/{repository_id}` | [Add a repository to the list of repositories allowed to use self-hosted runners in an organization](https://docs.github.com/rest/actions/permissions#add-a-repository-to-the-list-of-repositories-allowed-to-use-self-hosted-runners-in-an-organization) |
| `enable_workflow` | `PUT /repos/{owner}/{repo}/actions/workflows/{workflow_id}/enable` | [Enable a workflow](https://docs.github.com/rest/actions/workflows#enable-a-workflow) |
| `force_cancel_workflow_run` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/force-cancel` | [Force cancel a workflow run](https://docs.github.com/rest/actions/workflow-runs#force-cancel-a-workflow-run) |
| `generate_runner_jitconfig_for_enterprise` | `POST /enterprises/{enterprise}/actions/runners/generate-jitconfig` | [Create configuration for a just-in-time runner for an Enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-an-enterprise) |
| `generate_runner_jitconfig_for_org` | `POST /orgs/{org}/actions/runners/generate-jitconfig` | [Create configuration for a just-in-time runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-an-organization) |
| `generate_runner_jitconfig_for_repo` | `POST /repos/{owner}/{repo}/actions/runners/generate-jitconfig` | [Create configuration for a just-in-time runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-a-repository) |
| `get_actions_cache_list` | `GET /repos/{owner}/{repo}/actions/caches` | [List GitHub Actions caches for a repository](https://docs.github.com/rest/actions/cache#list-github-actions-caches-for-a-repository) |
| `get_actions_cache_retention_limit_for_enterprise` | `GET /enterprises/{enterprise}/actions/cache/retention-limit` | [Get GitHub Actions cache retention limit for an enterprise](https://docs.github.com/rest/actions/cache#get-github-actions-cache-retention-limit-for-an-enterprise) |
| `get_actions_cache_retention_limit_for_organization` | `GET /organizations/{org}/actions/cache/retention-limit` | [Get GitHub Actions cache retention limit for an organization](https://docs.github.com/rest/actions/cache#get-github-actions-cache-retention-limit-for-an-organization) |
| `get_actions_cache_retention_limit_for_repository` | `GET /repos/{owner}/{repo}/actions/cache/retention-limit` | [Get GitHub Actions cache retention limit for a repository](https://docs.github.com/rest/actions/cache#get-github-actions-cache-retention-limit-for-a-repository) |
| `get_actions_cache_storage_limit_for_enterprise` | `GET /enterprises/{enterprise}/actions/cache/storage-limit` | [Get GitHub Actions cache storage limit for an enterprise](https://docs.github.com/rest/actions/cache#get-github-actions-cache-storage-limit-for-an-enterprise) |
| `get_actions_cache_storage_limit_for_organization` | `GET /organizations/{org}/actions/cache/storage-limit` | [Get GitHub Actions cache storage limit for an organization](https://docs.github.com/rest/actions/cache#get-github-actions-cache-storage-limit-for-an-organization) |
| `get_actions_cache_storage_limit_for_repository` | `GET /repos/{owner}/{repo}/actions/cache/storage-limit` | [Get GitHub Actions cache storage limit for a repository](https://docs.github.com/rest/actions/cache#get-github-actions-cache-storage-limit-for-a-repository) |
| `get_actions_cache_usage` | `GET /repos/{owner}/{repo}/actions/cache/usage` | [Get GitHub Actions cache usage for a repository](https://docs.github.com/rest/actions/cache#get-github-actions-cache-usage-for-a-repository) |
| `get_actions_cache_usage_by_repo_for_org` | `GET /orgs/{org}/actions/cache/usage-by-repository` | [List repositories with GitHub Actions cache usage for an organization](https://docs.github.com/rest/actions/cache#list-repositories-with-github-actions-cache-usage-for-an-organization) |
| `get_actions_cache_usage_for_enterprise` | `GET /enterprises/{enterprise}/actions/cache/usage` | [Get GitHub Actions cache usage for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/cache#get-github-actions-cache-usage-for-an-enterprise) |
| `get_actions_cache_usage_for_org` | `GET /orgs/{org}/actions/cache/usage` | [Get GitHub Actions cache usage for an organization](https://docs.github.com/rest/actions/cache#get-github-actions-cache-usage-for-an-organization) |
| `get_allowed_actions_organization` | `GET /orgs/{org}/actions/permissions/selected-actions` | [Get allowed actions and reusable workflows for an organization](https://docs.github.com/rest/actions/permissions#get-allowed-actions-and-reusable-workflows-for-an-organization) |
| `get_allowed_actions_repository` | `GET /repos/{owner}/{repo}/actions/permissions/selected-actions` | [Get allowed actions and reusable workflows for a repository](https://docs.github.com/rest/actions/permissions#get-allowed-actions-and-reusable-workflows-for-a-repository) |
| `get_artifact` | `GET /repos/{owner}/{repo}/actions/artifacts/{artifact_id}` | [Get an artifact](https://docs.github.com/rest/actions/artifacts#get-an-artifact) |
| `get_artifact_and_log_retention_settings_organization` | `GET /orgs/{org}/actions/permissions/artifact-and-log-retention` | [Get artifact and log retention settings for an organization](https://docs.github.com/rest/actions/permissions#get-artifact-and-log-retention-settings-for-an-organization) |
| `get_artifact_and_log_retention_settings_repository` | `GET /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention` | [Get artifact and log retention settings for a repository](https://docs.github.com/rest/actions/permissions#get-artifact-and-log-retention-settings-for-a-repository) |
| `get_concurrency_group_for_repository` | `GET /repos/{owner}/{repo}/actions/concurrency_groups/{concurrency_group_name}` | [Get a concurrency group for a repository](https://docs.github.com/rest/actions/concurrency-groups#get-a-concurrency-group-for-a-repository) |
| `get_custom_image_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/custom/{image_definition_id}` | [Get an enterprise custom image definition for GitHub Actions Hosted Runners](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-an-enterprise-custom-image-definition-for-github-actions-hosted-runners) |
| `get_custom_image_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}` | [Get a custom image definition for GitHub Actions Hosted Runners](https://docs.github.com/rest/actions/hosted-runners#get-a-custom-image-definition-for-github-actions-hosted-runners) |
| `get_custom_image_version_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}` | [Get an image version of an enterprise custom image for GitHub Actions Hosted Runners](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-an-image-version-of-an-enterprise-custom-image-for-github-actions-hosted-runners) |
| `get_custom_image_version_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions/{version}` | [Get an image version of a custom image for GitHub Actions Hosted Runners](https://docs.github.com/rest/actions/hosted-runners#get-an-image-version-of-a-custom-image-for-github-actions-hosted-runners) |
| `get_custom_oidc_sub_claim_for_repo` | `GET /repos/{owner}/{repo}/actions/oidc/customization/sub` | [Get the customization template for an OIDC subject claim for a repository](https://docs.github.com/rest/actions/oidc#get-the-customization-template-for-an-oidc-subject-claim-for-a-repository) |
| `get_enterprise_actions_policies` | `GET /enterprises/{enterprise}/actions/policies` | [List enterprise Actions policies](https://docs.github.com/enterprise-cloud@latest/rest/actions/policies#list-enterprise-actions-policies) |
| `get_enterprise_actions_policy` | `GET /enterprises/{enterprise}/actions/policies/{policy_id}` | [Get an enterprise Actions policy](https://docs.github.com/enterprise-cloud@latest/rest/actions/policies#get-an-enterprise-actions-policy) |
| `get_environment_public_key` | `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/public-key` | [Get an environment public key](https://docs.github.com/rest/actions/secrets#get-an-environment-public-key) |
| `get_environment_secret` | `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets/{secret_name}` | [Get an environment secret](https://docs.github.com/rest/actions/secrets#get-an-environment-secret) |
| `get_environment_variable` | `GET /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}` | [Get an environment variable](https://docs.github.com/rest/actions/variables#get-an-environment-variable) |
| `get_fork_pr_contributor_approval_permissions_organization` | `GET /orgs/{org}/actions/permissions/fork-pr-contributor-approval` | [Get fork PR contributor approval permissions for an organization](https://docs.github.com/rest/actions/permissions#get-fork-pr-contributor-approval-permissions-for-an-organization) |
| `get_fork_pr_contributor_approval_permissions_repository` | `GET /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval` | [Get fork PR contributor approval permissions for a repository](https://docs.github.com/rest/actions/permissions#get-fork-pr-contributor-approval-permissions-for-a-repository) |
| `get_github_actions_default_workflow_permissions_enterprise` | `GET /enterprises/{enterprise}/actions/permissions/workflow` | [Get default workflow permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-default-workflow-permissions-for-an-enterprise) |
| `get_github_actions_default_workflow_permissions_organization` | `GET /orgs/{org}/actions/permissions/workflow` | [Get default workflow permissions for an organization](https://docs.github.com/rest/actions/permissions#get-default-workflow-permissions-for-an-organization) |
| `get_github_actions_default_workflow_permissions_repository` | `GET /repos/{owner}/{repo}/actions/permissions/workflow` | [Get default workflow permissions for a repository](https://docs.github.com/rest/actions/permissions#get-default-workflow-permissions-for-a-repository) |
| `get_github_actions_permissions_organization` | `GET /orgs/{org}/actions/permissions` | [Get GitHub Actions permissions for an organization](https://docs.github.com/rest/actions/permissions#get-github-actions-permissions-for-an-organization) |
| `get_github_actions_permissions_repository` | `GET /repos/{owner}/{repo}/actions/permissions` | [Get GitHub Actions permissions for a repository](https://docs.github.com/rest/actions/permissions#get-github-actions-permissions-for-a-repository) |
| `get_hosted_runner_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/{hosted_runner_id}` | [Get a GitHub-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-a-github-hosted-runner-for-an-enterprise) |
| `get_hosted_runner_for_org` | `GET /orgs/{org}/actions/hosted-runners/{hosted_runner_id}` | [Get a GitHub-hosted runner for an organization](https://docs.github.com/rest/actions/hosted-runners#get-a-github-hosted-runner-for-an-organization) |
| `get_hosted_runners_github_owned_images_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/github-owned` | [Get GitHub-owned images for GitHub-hosted runners in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-github-owned-images-for-github-hosted-runners-in-an-enterprise) |
| `get_hosted_runners_github_owned_images_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/github-owned` | [Get GitHub-owned images for GitHub-hosted runners in an organization](https://docs.github.com/rest/actions/hosted-runners#get-github-owned-images-for-github-hosted-runners-in-an-organization) |
| `get_hosted_runners_limits_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/limits` | [Get limits on GitHub-hosted runners for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-limits-on-github-hosted-runners-for-an-enterprise) |
| `get_hosted_runners_limits_for_org` | `GET /orgs/{org}/actions/hosted-runners/limits` | [Get limits on GitHub-hosted runners for an organization](https://docs.github.com/rest/actions/hosted-runners#get-limits-on-github-hosted-runners-for-an-organization) |
| `get_hosted_runners_machine_specs_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/machine-sizes` | [Get GitHub-hosted runners machine specs for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-github-hosted-runners-machine-specs-for-an-enterprise) |
| `get_hosted_runners_machine_specs_for_org` | `GET /orgs/{org}/actions/hosted-runners/machine-sizes` | [Get GitHub-hosted runners machine specs for an organization](https://docs.github.com/rest/actions/hosted-runners#get-github-hosted-runners-machine-specs-for-an-organization) |
| `get_hosted_runners_partner_images_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/partner` | [Get partner images for GitHub-hosted runners in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-partner-images-for-github-hosted-runners-in-an-enterprise) |
| `get_hosted_runners_partner_images_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/partner` | [Get partner images for GitHub-hosted runners in an organization](https://docs.github.com/rest/actions/hosted-runners#get-partner-images-for-github-hosted-runners-in-an-organization) |
| `get_hosted_runners_platforms_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/platforms` | [Get platforms for GitHub-hosted runners in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#get-platforms-for-github-hosted-runners-in-an-enterprise) |
| `get_hosted_runners_platforms_for_org` | `GET /orgs/{org}/actions/hosted-runners/platforms` | [Get platforms for GitHub-hosted runners in an organization](https://docs.github.com/rest/actions/hosted-runners#get-platforms-for-github-hosted-runners-in-an-organization) |
| `get_job_for_workflow_run` | `GET /repos/{owner}/{repo}/actions/jobs/{job_id}` | [Get a job for a workflow run](https://docs.github.com/rest/actions/workflow-jobs#get-a-job-for-a-workflow-run) |
| `get_org_actions_policies` | `GET /orgs/{org}/actions/policies` | [List organization Actions policies](https://docs.github.com/rest/actions/policies#list-organization-actions-policies) |
| `get_org_actions_policy` | `GET /orgs/{org}/actions/policies/{policy_id}` | [Get an organization Actions policy](https://docs.github.com/rest/actions/policies#get-an-organization-actions-policy) |
| `get_org_public_key` | `GET /orgs/{org}/actions/secrets/public-key` | [Get an organization public key](https://docs.github.com/rest/actions/secrets#get-an-organization-public-key) |
| `get_org_secret` | `GET /orgs/{org}/actions/secrets/{secret_name}` | [Get an organization secret](https://docs.github.com/rest/actions/secrets#get-an-organization-secret) |
| `get_org_variable` | `GET /orgs/{org}/actions/variables/{name}` | [Get an organization variable](https://docs.github.com/rest/actions/variables#get-an-organization-variable) |
| `get_pending_deployments_for_run` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments` | [Get pending deployments for a workflow run](https://docs.github.com/rest/actions/workflow-runs#get-pending-deployments-for-a-workflow-run) |
| `get_private_repo_fork_pr_workflows_settings_organization` | `GET /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos` | [Get private repo fork PR workflow settings for an organization](https://docs.github.com/rest/actions/permissions#get-private-repo-fork-pr-workflow-settings-for-an-organization) |
| `get_private_repo_fork_pr_workflows_settings_repository` | `GET /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos` | [Get private repo fork PR workflow settings for a repository](https://docs.github.com/rest/actions/permissions#get-private-repo-fork-pr-workflow-settings-for-a-repository) |
| `get_repo_actions_policies` | `GET /repos/{owner}/{repo}/actions/policies` | [List repository Actions policies](https://docs.github.com/rest/actions/policies#list-repository-actions-policies) |
| `get_repo_actions_policy` | `GET /repos/{owner}/{repo}/actions/policies/{policy_id}` | [Get a repository Actions policy](https://docs.github.com/rest/actions/policies#get-a-repository-actions-policy) |
| `get_repo_public_key` | `GET /repos/{owner}/{repo}/actions/secrets/public-key` | [Get a repository public key](https://docs.github.com/rest/actions/secrets#get-a-repository-public-key) |
| `get_repo_secret` | `GET /repos/{owner}/{repo}/actions/secrets/{secret_name}` | [Get a repository secret](https://docs.github.com/rest/actions/secrets#get-a-repository-secret) |
| `get_repo_variable` | `GET /repos/{owner}/{repo}/actions/variables/{name}` | [Get a repository variable](https://docs.github.com/rest/actions/variables#get-a-repository-variable) |
| `get_reviews_for_run` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/approvals` | [Get the review history for a workflow run](https://docs.github.com/rest/actions/workflow-runs#get-the-review-history-for-a-workflow-run) |
| `get_runner_version_deprecation_for_org` | `GET /orgs/{org}/actions/runners/deprecations/{version}` | [Get runner version end-of-life schedule for an organization](https://docs.github.com/rest/actions/self-hosted-runners#get-runner-version-end-of-life-schedule-for-an-organization) |
| `get_runner_version_deprecation_for_repo` | `GET /repos/{owner}/{repo}/actions/runners/deprecations/{version}` | [Get runner version end-of-life schedule for a repository](https://docs.github.com/rest/actions/self-hosted-runners#get-runner-version-end-of-life-schedule-for-a-repository) |
| `get_self_hosted_runner_for_org` | `GET /orgs/{org}/actions/runners/{runner_id}` | [Get a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#get-a-self-hosted-runner-for-an-organization) |
| `get_self_hosted_runner_for_repo` | `GET /repos/{owner}/{repo}/actions/runners/{runner_id}` | [Get a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#get-a-self-hosted-runner-for-a-repository) |
| `get_self_hosted_runner_group_for_org` | `GET /orgs/{org}/actions/runner-groups/{runner_group_id}` | [Get a self-hosted runner group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#get-a-self-hosted-runner-group-for-an-organization) |
| `get_self_hosted_runners_permissions_organization` | `GET /orgs/{org}/actions/permissions/self-hosted-runners` | [Get self-hosted runners settings for an organization](https://docs.github.com/rest/actions/permissions#get-self-hosted-runners-settings-for-an-organization) |
| `get_workflow` | `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}` | [Get a workflow](https://docs.github.com/rest/actions/workflows#get-a-workflow) |
| `get_workflow_access_to_repository` | `GET /repos/{owner}/{repo}/actions/permissions/access` | [Get the level of access for workflows outside of the repository](https://docs.github.com/rest/actions/permissions#get-the-level-of-access-for-workflows-outside-of-the-repository) |
| `get_workflow_run` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}` | [Get a workflow run](https://docs.github.com/rest/actions/workflow-runs#get-a-workflow-run) |
| `get_workflow_run_attempt` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}` | [Get a workflow run attempt](https://docs.github.com/rest/actions/workflow-runs#get-a-workflow-run-attempt) |
| `get_workflow_run_usage` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/timing` | [Get workflow run usage](https://docs.github.com/rest/actions/workflow-runs#get-workflow-run-usage) |
| `get_workflow_usage` | `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/timing` | [Get workflow usage](https://docs.github.com/rest/actions/workflows#get-workflow-usage) |
| `list_artifacts_for_repo` | `GET /repos/{owner}/{repo}/actions/artifacts` | [List artifacts for a repository](https://docs.github.com/rest/actions/artifacts#list-artifacts-for-a-repository) |
| `list_concurrency_groups_for_repository` | `GET /repos/{owner}/{repo}/actions/concurrency_groups` | [List concurrency groups for a repository](https://docs.github.com/rest/actions/concurrency-groups#list-concurrency-groups-for-a-repository) |
| `list_concurrency_groups_for_workflow_run` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/concurrency_groups` | [List concurrency groups for a workflow run](https://docs.github.com/rest/actions/concurrency-groups#list-concurrency-groups-for-a-workflow-run) |
| `list_custom_image_versions_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/custom/{image_definition_id}/versions` | [List image versions of a custom image for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#list-image-versions-of-a-custom-image-for-an-enterprise) |
| `list_custom_image_versions_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/custom/{image_definition_id}/versions` | [List image versions of a custom image for an organization](https://docs.github.com/rest/actions/hosted-runners#list-image-versions-of-a-custom-image-for-an-organization) |
| `list_custom_images_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners/images/custom` | [List custom images for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#list-custom-images-for-an-enterprise) |
| `list_custom_images_for_org` | `GET /orgs/{org}/actions/hosted-runners/images/custom` | [List custom images for an organization](https://docs.github.com/rest/actions/hosted-runners#list-custom-images-for-an-organization) |
| `list_environment_secrets` | `GET /repos/{owner}/{repo}/environments/{environment_name}/secrets` | [List environment secrets](https://docs.github.com/rest/actions/secrets#list-environment-secrets) |
| `list_environment_variables` | `GET /repos/{owner}/{repo}/environments/{environment_name}/variables` | [List environment variables](https://docs.github.com/rest/actions/variables#list-environment-variables) |
| `list_github_hosted_runners_in_group_for_org` | `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/hosted-runners` | [List GitHub-hosted runners in a group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#list-github-hosted-runners-in-a-group-for-an-organization) |
| `list_hosted_runners_for_enterprise` | `GET /enterprises/{enterprise}/actions/hosted-runners` | [List GitHub-hosted runners for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#list-github-hosted-runners-for-an-enterprise) |
| `list_hosted_runners_for_org` | `GET /orgs/{org}/actions/hosted-runners` | [List GitHub-hosted runners for an organization](https://docs.github.com/rest/actions/hosted-runners#list-github-hosted-runners-for-an-organization) |
| `list_jobs_for_workflow_run` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/jobs` | [List jobs for a workflow run](https://docs.github.com/rest/actions/workflow-jobs#list-jobs-for-a-workflow-run) |
| `list_jobs_for_workflow_run_attempt` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/attempts/{attempt_number}/jobs` | [List jobs for a workflow run attempt](https://docs.github.com/rest/actions/workflow-jobs#list-jobs-for-a-workflow-run-attempt) |
| `list_labels_for_self_hosted_runner_for_org` | `GET /orgs/{org}/actions/runners/{runner_id}/labels` | [List labels for a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#list-labels-for-a-self-hosted-runner-for-an-organization) |
| `list_labels_for_self_hosted_runner_for_repo` | `GET /repos/{owner}/{repo}/actions/runners/{runner_id}/labels` | [List labels for a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#list-labels-for-a-self-hosted-runner-for-a-repository) |
| `list_org_secrets` | `GET /orgs/{org}/actions/secrets` | [List organization secrets](https://docs.github.com/rest/actions/secrets#list-organization-secrets) |
| `list_org_variables` | `GET /orgs/{org}/actions/variables` | [List organization variables](https://docs.github.com/rest/actions/variables#list-organization-variables) |
| `list_repo_access_to_self_hosted_runner_group_in_org` | `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories` | [List repository access to a self-hosted runner group in an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#list-repository-access-to-a-self-hosted-runner-group-in-an-organization) |
| `list_repo_organization_secrets` | `GET /repos/{owner}/{repo}/actions/organization-secrets` | [List repository organization secrets](https://docs.github.com/rest/actions/secrets#list-repository-organization-secrets) |
| `list_repo_organization_variables` | `GET /repos/{owner}/{repo}/actions/organization-variables` | [List repository organization variables](https://docs.github.com/rest/actions/variables#list-repository-organization-variables) |
| `list_repo_secrets` | `GET /repos/{owner}/{repo}/actions/secrets` | [List repository secrets](https://docs.github.com/rest/actions/secrets#list-repository-secrets) |
| `list_repo_variables` | `GET /repos/{owner}/{repo}/actions/variables` | [List repository variables](https://docs.github.com/rest/actions/variables#list-repository-variables) |
| `list_repo_workflows` | `GET /repos/{owner}/{repo}/actions/workflows` | [List repository workflows](https://docs.github.com/rest/actions/workflows#list-repository-workflows) |
| `list_runner_applications_for_org` | `GET /orgs/{org}/actions/runners/downloads` | [List runner applications for an organization](https://docs.github.com/rest/actions/self-hosted-runners#list-runner-applications-for-an-organization) |
| `list_runner_applications_for_repo` | `GET /repos/{owner}/{repo}/actions/runners/downloads` | [List runner applications for a repository](https://docs.github.com/rest/actions/self-hosted-runners#list-runner-applications-for-a-repository) |
| `list_selected_repos_for_org_secret` | `GET /orgs/{org}/actions/secrets/{secret_name}/repositories` | [List selected repositories for an organization secret](https://docs.github.com/rest/actions/secrets#list-selected-repositories-for-an-organization-secret) |
| `list_selected_repos_for_org_variable` | `GET /orgs/{org}/actions/variables/{name}/repositories` | [List selected repositories for an organization variable](https://docs.github.com/rest/actions/variables#list-selected-repositories-for-an-organization-variable) |
| `list_selected_repositories_enabled_github_actions_organization` | `GET /orgs/{org}/actions/permissions/repositories` | [List selected repositories enabled for GitHub Actions in an organization](https://docs.github.com/rest/actions/permissions#list-selected-repositories-enabled-for-github-actions-in-an-organization) |
| `list_selected_repositories_self_hosted_runners_organization` | `GET /orgs/{org}/actions/permissions/self-hosted-runners/repositories` | [List repositories allowed to use self-hosted runners in an organization](https://docs.github.com/rest/actions/permissions#list-repositories-allowed-to-use-self-hosted-runners-in-an-organization) |
| `list_self_hosted_runner_groups_for_org` | `GET /orgs/{org}/actions/runner-groups` | [List self-hosted runner groups for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#list-self-hosted-runner-groups-for-an-organization) |
| `list_self_hosted_runners_for_org` | `GET /orgs/{org}/actions/runners` | [List self-hosted runners for an organization](https://docs.github.com/rest/actions/self-hosted-runners#list-self-hosted-runners-for-an-organization) |
| `list_self_hosted_runners_for_repo` | `GET /repos/{owner}/{repo}/actions/runners` | [List self-hosted runners for a repository](https://docs.github.com/rest/actions/self-hosted-runners#list-self-hosted-runners-for-a-repository) |
| `list_self_hosted_runners_in_group_for_org` | `GET /orgs/{org}/actions/runner-groups/{runner_group_id}/runners` | [List self-hosted runners in a group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#list-self-hosted-runners-in-a-group-for-an-organization) |
| `list_workflow_run_artifacts` | `GET /repos/{owner}/{repo}/actions/runs/{run_id}/artifacts` | [List workflow run artifacts](https://docs.github.com/rest/actions/artifacts#list-workflow-run-artifacts) |
| `list_workflow_runs` | `GET /repos/{owner}/{repo}/actions/workflows/{workflow_id}/runs` | [List workflow runs for a workflow](https://docs.github.com/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow) |
| `list_workflow_runs_for_repo` | `GET /repos/{owner}/{repo}/actions/runs` | [List workflow runs for a repository](https://docs.github.com/rest/actions/workflow-runs#list-workflow-runs-for-a-repository) |
| `re_run_job_for_workflow_run` | `POST /repos/{owner}/{repo}/actions/jobs/{job_id}/rerun` | [Re-run a job from a workflow run](https://docs.github.com/rest/actions/workflow-runs#re-run-a-job-from-a-workflow-run) |
| `re_run_workflow` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun` | [Re-run a workflow](https://docs.github.com/rest/actions/workflow-runs#re-run-a-workflow) |
| `re_run_workflow_failed_jobs` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/rerun-failed-jobs` | [Re-run failed jobs from a workflow run](https://docs.github.com/rest/actions/workflow-runs#re-run-failed-jobs-from-a-workflow-run) |
| `remove_all_custom_labels_from_self_hosted_runner_for_org` | `DELETE /orgs/{org}/actions/runners/{runner_id}/labels` | [Remove all custom labels from a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#remove-all-custom-labels-from-a-self-hosted-runner-for-an-organization) |
| `remove_all_custom_labels_from_self_hosted_runner_for_repo` | `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels` | [Remove all custom labels from a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#remove-all-custom-labels-from-a-self-hosted-runner-for-a-repository) |
| `remove_custom_label_from_self_hosted_runner_for_org` | `DELETE /orgs/{org}/actions/runners/{runner_id}/labels/{name}` | [Remove a custom label from a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#remove-a-custom-label-from-a-self-hosted-runner-for-an-organization) |
| `remove_custom_label_from_self_hosted_runner_for_repo` | `DELETE /repos/{owner}/{repo}/actions/runners/{runner_id}/labels/{name}` | [Remove a custom label from a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#remove-a-custom-label-from-a-self-hosted-runner-for-a-repository) |
| `remove_repo_access_to_self_hosted_runner_group_in_org` | `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories/{repository_id}` | [Remove repository access to a self-hosted runner group in an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#remove-repository-access-to-a-self-hosted-runner-group-in-an-organization) |
| `remove_selected_repo_from_org_secret` | `DELETE /orgs/{org}/actions/secrets/{secret_name}/repositories/{repository_id}` | [Remove selected repository from an organization secret](https://docs.github.com/rest/actions/secrets#remove-selected-repository-from-an-organization-secret) |
| `remove_selected_repo_from_org_variable` | `DELETE /orgs/{org}/actions/variables/{name}/repositories/{repository_id}` | [Remove selected repository from an organization variable](https://docs.github.com/rest/actions/variables#remove-selected-repository-from-an-organization-variable) |
| `remove_self_hosted_runner_from_group_for_org` | `DELETE /orgs/{org}/actions/runner-groups/{runner_group_id}/runners/{runner_id}` | [Remove a self-hosted runner from a group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#remove-a-self-hosted-runner-from-a-group-for-an-organization) |
| `review_custom_gates_for_run` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/deployment_protection_rule` | [Review custom deployment protection rules for a workflow run](https://docs.github.com/rest/actions/workflow-runs#review-custom-deployment-protection-rules-for-a-workflow-run) |
| `review_pending_deployments_for_run` | `POST /repos/{owner}/{repo}/actions/runs/{run_id}/pending_deployments` | [Review pending deployments for a workflow run](https://docs.github.com/rest/actions/workflow-runs#review-pending-deployments-for-a-workflow-run) |
| `set_actions_cache_retention_limit_for_enterprise` | `PUT /enterprises/{enterprise}/actions/cache/retention-limit` | [Set GitHub Actions cache retention limit for an enterprise](https://docs.github.com/rest/actions/cache#set-github-actions-cache-retention-limit-for-an-enterprise) |
| `set_actions_cache_retention_limit_for_organization` | `PUT /organizations/{org}/actions/cache/retention-limit` | [Set GitHub Actions cache retention limit for an organization](https://docs.github.com/rest/actions/cache#set-github-actions-cache-retention-limit-for-an-organization) |
| `set_actions_cache_retention_limit_for_repository` | `PUT /repos/{owner}/{repo}/actions/cache/retention-limit` | [Set GitHub Actions cache retention limit for a repository](https://docs.github.com/rest/actions/cache#set-github-actions-cache-retention-limit-for-a-repository) |
| `set_actions_cache_storage_limit_for_enterprise` | `PUT /enterprises/{enterprise}/actions/cache/storage-limit` | [Set GitHub Actions cache storage limit for an enterprise](https://docs.github.com/rest/actions/cache#set-github-actions-cache-storage-limit-for-an-enterprise) |
| `set_actions_cache_storage_limit_for_organization` | `PUT /organizations/{org}/actions/cache/storage-limit` | [Set GitHub Actions cache storage limit for an organization](https://docs.github.com/rest/actions/cache#set-github-actions-cache-storage-limit-for-an-organization) |
| `set_actions_cache_storage_limit_for_repository` | `PUT /repos/{owner}/{repo}/actions/cache/storage-limit` | [Set GitHub Actions cache storage limit for a repository](https://docs.github.com/rest/actions/cache#set-github-actions-cache-storage-limit-for-a-repository) |
| `set_actions_oidc_custom_issuer_policy_for_enterprise` | `PUT /enterprises/{enterprise}/actions/oidc/customization/issuer` | [Set the GitHub Actions OIDC custom issuer policy for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/oidc#set-the-github-actions-oidc-custom-issuer-policy-for-an-enterprise) |
| `set_allowed_actions_organization` | `PUT /orgs/{org}/actions/permissions/selected-actions` | [Set allowed actions for an organization](https://docs.github.com/rest/actions/permissions#set-allowed-actions-and-reusable-workflows-for-an-organization) |
| `set_allowed_actions_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/selected-actions` | [Set allowed actions for a repository](https://docs.github.com/rest/actions/permissions#set-allowed-actions-and-reusable-workflows-for-a-repository) |
| `set_artifact_and_log_retention_settings_organization` | `PUT /orgs/{org}/actions/permissions/artifact-and-log-retention` | [Set artifact and log retention settings for an organization](https://docs.github.com/rest/actions/permissions#set-artifact-and-log-retention-settings-for-an-organization) |
| `set_artifact_and_log_retention_settings_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/artifact-and-log-retention` | [Set artifact and log retention settings for a repository](https://docs.github.com/rest/actions/permissions#set-artifact-and-log-retention-settings-for-a-repository) |
| `set_custom_labels_for_self_hosted_runner_for_org` | `PUT /orgs/{org}/actions/runners/{runner_id}/labels` | [Set custom labels for a self-hosted runner for an organization](https://docs.github.com/rest/actions/self-hosted-runners#set-custom-labels-for-a-self-hosted-runner-for-an-organization) |
| `set_custom_labels_for_self_hosted_runner_for_repo` | `PUT /repos/{owner}/{repo}/actions/runners/{runner_id}/labels` | [Set custom labels for a self-hosted runner for a repository](https://docs.github.com/rest/actions/self-hosted-runners#set-custom-labels-for-a-self-hosted-runner-for-a-repository) |
| `set_custom_oidc_sub_claim_for_repo` | `PUT /repos/{owner}/{repo}/actions/oidc/customization/sub` | [Set the customization template for an OIDC subject claim for a repository](https://docs.github.com/rest/actions/oidc#set-the-customization-template-for-an-oidc-subject-claim-for-a-repository) |
| `set_fork_pr_contributor_approval_permissions_organization` | `PUT /orgs/{org}/actions/permissions/fork-pr-contributor-approval` | [Set fork PR contributor approval permissions for an organization](https://docs.github.com/rest/actions/permissions#set-fork-pr-contributor-approval-permissions-for-an-organization) |
| `set_fork_pr_contributor_approval_permissions_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-contributor-approval` | [Set fork PR contributor approval permissions for a repository](https://docs.github.com/rest/actions/permissions#set-fork-pr-contributor-approval-permissions-for-a-repository) |
| `set_github_actions_default_workflow_permissions_enterprise` | `PUT /enterprises/{enterprise}/actions/permissions/workflow` | [Set default workflow permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-default-workflow-permissions-for-an-enterprise) |
| `set_github_actions_default_workflow_permissions_organization` | `PUT /orgs/{org}/actions/permissions/workflow` | [Set default workflow permissions for an organization](https://docs.github.com/rest/actions/permissions#set-default-workflow-permissions-for-an-organization) |
| `set_github_actions_default_workflow_permissions_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/workflow` | [Set default workflow permissions for a repository](https://docs.github.com/rest/actions/permissions#set-default-workflow-permissions-for-a-repository) |
| `set_github_actions_permissions_organization` | `PUT /orgs/{org}/actions/permissions` | [Set GitHub Actions permissions for an organization](https://docs.github.com/rest/actions/permissions#set-github-actions-permissions-for-an-organization) |
| `set_github_actions_permissions_repository` | `PUT /repos/{owner}/{repo}/actions/permissions` | [Set GitHub Actions permissions for a repository](https://docs.github.com/rest/actions/permissions#set-github-actions-permissions-for-a-repository) |
| `set_private_repo_fork_pr_workflows_settings_organization` | `PUT /orgs/{org}/actions/permissions/fork-pr-workflows-private-repos` | [Set private repo fork PR workflow settings for an organization](https://docs.github.com/rest/actions/permissions#set-private-repo-fork-pr-workflow-settings-for-an-organization) |
| `set_private_repo_fork_pr_workflows_settings_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/fork-pr-workflows-private-repos` | [Set private repo fork PR workflow settings for a repository](https://docs.github.com/rest/actions/permissions#set-private-repo-fork-pr-workflow-settings-for-a-repository) |
| `set_repo_access_to_self_hosted_runner_group_in_org` | `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/repositories` | [Set repository access for a self-hosted runner group in an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#set-repository-access-for-a-self-hosted-runner-group-in-an-organization) |
| `set_selected_repos_for_org_secret` | `PUT /orgs/{org}/actions/secrets/{secret_name}/repositories` | [Set selected repositories for an organization secret](https://docs.github.com/rest/actions/secrets#set-selected-repositories-for-an-organization-secret) |
| `set_selected_repos_for_org_variable` | `PUT /orgs/{org}/actions/variables/{name}/repositories` | [Set selected repositories for an organization variable](https://docs.github.com/rest/actions/variables#set-selected-repositories-for-an-organization-variable) |
| `set_selected_repositories_enabled_github_actions_organization` | `PUT /orgs/{org}/actions/permissions/repositories` | [Set selected repositories enabled for GitHub Actions in an organization](https://docs.github.com/rest/actions/permissions#set-selected-repositories-enabled-for-github-actions-in-an-organization) |
| `set_selected_repositories_self_hosted_runners_organization` | `PUT /orgs/{org}/actions/permissions/self-hosted-runners/repositories` | [Set repositories allowed to use self-hosted runners in an organization](https://docs.github.com/rest/actions/permissions#set-repositories-allowed-to-use-self-hosted-runners-in-an-organization) |
| `set_self_hosted_runners_in_group_for_org` | `PUT /orgs/{org}/actions/runner-groups/{runner_group_id}/runners` | [Set self-hosted runners in a group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#set-self-hosted-runners-in-a-group-for-an-organization) |
| `set_self_hosted_runners_permissions_organization` | `PUT /orgs/{org}/actions/permissions/self-hosted-runners` | [Set self-hosted runners settings for an organization](https://docs.github.com/rest/actions/permissions#set-self-hosted-runners-settings-for-an-organization) |
| `set_workflow_access_to_repository` | `PUT /repos/{owner}/{repo}/actions/permissions/access` | [Set the level of access for workflows outside of the repository](https://docs.github.com/rest/actions/permissions#set-the-level-of-access-for-workflows-outside-of-the-repository) |
| `update_enterprise_actions_policy` | `PUT /enterprises/{enterprise}/actions/policies/{policy_id}` | [Update an enterprise Actions policy](https://docs.github.com/enterprise-cloud@latest/rest/actions/policies#update-an-enterprise-actions-policy) |
| `update_environment_variable` | `PATCH /repos/{owner}/{repo}/environments/{environment_name}/variables/{name}` | [Update an environment variable](https://docs.github.com/rest/actions/variables#update-an-environment-variable) |
| `update_hosted_runner_for_enterprise` | `PATCH /enterprises/{enterprise}/actions/hosted-runners/{hosted_runner_id}` | [Update a GitHub-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/hosted-runners#update-a-github-hosted-runner-for-an-enterprise) |
| `update_hosted_runner_for_org` | `PATCH /orgs/{org}/actions/hosted-runners/{hosted_runner_id}` | [Update a GitHub-hosted runner for an organization](https://docs.github.com/rest/actions/hosted-runners#update-a-github-hosted-runner-for-an-organization) |
| `update_org_actions_policy` | `PUT /orgs/{org}/actions/policies/{policy_id}` | [Update an organization Actions policy](https://docs.github.com/rest/actions/policies#update-an-organization-actions-policy) |
| `update_org_variable` | `PATCH /orgs/{org}/actions/variables/{name}` | [Update an organization variable](https://docs.github.com/rest/actions/variables#update-an-organization-variable) |
| `update_repo_actions_policy` | `PUT /repos/{owner}/{repo}/actions/policies/{policy_id}` | [Update a repository Actions policy](https://docs.github.com/rest/actions/policies#update-a-repository-actions-policy) |
| `update_repo_variable` | `PATCH /repos/{owner}/{repo}/actions/variables/{name}` | [Update a repository variable](https://docs.github.com/rest/actions/variables#update-a-repository-variable) |
| `update_self_hosted_runner_group_for_org` | `PATCH /orgs/{org}/actions/runner-groups/{runner_group_id}` | [Update a self-hosted runner group for an organization](https://docs.github.com/rest/actions/self-hosted-runner-groups#update-a-self-hosted-runner-group-for-an-organization) |

## activity

| Method | HTTP | Summary |
| --- | --- | --- |
| `check_repo_is_starred_by_authenticated_user` | `GET /user/starred/{owner}/{repo}` | [Check if a repository is starred by the authenticated user](https://docs.github.com/rest/activity/starring#check-if-a-repository-is-starred-by-the-authenticated-user) |
| `delete_repo_subscription` | `DELETE /repos/{owner}/{repo}/subscription` | [Delete a repository subscription](https://docs.github.com/rest/activity/watching#delete-a-repository-subscription) |
| `delete_thread_subscription` | `DELETE /notifications/threads/{thread_id}/subscription` | [Delete a thread subscription](https://docs.github.com/rest/activity/notifications#delete-a-thread-subscription) |
| `get_feeds` | `GET /feeds` | [Get feeds](https://docs.github.com/rest/activity/feeds#get-feeds) |
| `get_repo_subscription` | `GET /repos/{owner}/{repo}/subscription` | [Get a repository subscription](https://docs.github.com/rest/activity/watching#get-a-repository-subscription) |
| `get_stargazer_count_for_repo` | `GET /repos/{owner}/{repo}/stargazers/count` | [Get stargazer count](https://docs.github.com/rest/activity/starring#get-stargazer-count) |
| `get_stargazer_history_for_repo` | `GET /repos/{owner}/{repo}/stargazers/history` | [Get repository star history](https://docs.github.com/rest/activity/starring#get-repository-star-history) |
| `get_thread` | `GET /notifications/threads/{thread_id}` | [Get a thread](https://docs.github.com/rest/activity/notifications#get-a-thread) |
| `get_thread_subscription_for_authenticated_user` | `GET /notifications/threads/{thread_id}/subscription` | [Get a thread subscription for the authenticated user](https://docs.github.com/rest/activity/notifications#get-a-thread-subscription-for-the-authenticated-user) |
| `list_events_for_authenticated_user` | `GET /users/{username}/events` | [List events for the authenticated user](https://docs.github.com/rest/activity/events#list-events-for-the-authenticated-user) |
| `list_notifications_for_authenticated_user` | `GET /notifications` | [List notifications for the authenticated user](https://docs.github.com/rest/activity/notifications#list-notifications-for-the-authenticated-user) |
| `list_org_events_for_authenticated_user` | `GET /users/{username}/events/orgs/{org}` | [List organization events for the authenticated user](https://docs.github.com/rest/activity/events#list-organization-events-for-the-authenticated-user) |
| `list_public_events` | `GET /events` | [List public events](https://docs.github.com/rest/activity/events#list-public-events) |
| `list_public_events_for_repo_network` | `GET /networks/{owner}/{repo}/events` | [List public events for a network of repositories](https://docs.github.com/rest/activity/events#list-public-events-for-a-network-of-repositories) |
| `list_public_events_for_user` | `GET /users/{username}/events/public` | [List public events for a user](https://docs.github.com/rest/activity/events#list-public-events-for-a-user) |
| `list_public_org_events` | `GET /orgs/{org}/events` | [List public organization events](https://docs.github.com/rest/activity/events#list-public-organization-events) |
| `list_received_events_for_user` | `GET /users/{username}/received_events` | [List events received by the authenticated user](https://docs.github.com/rest/activity/events#list-events-received-by-the-authenticated-user) |
| `list_received_public_events_for_user` | `GET /users/{username}/received_events/public` | [List public events received by a user](https://docs.github.com/rest/activity/events#list-public-events-received-by-a-user) |
| `list_repo_events` | `GET /repos/{owner}/{repo}/events` | [List repository events](https://docs.github.com/rest/activity/events#list-repository-events) |
| `list_repo_notifications_for_authenticated_user` | `GET /repos/{owner}/{repo}/notifications` | [List repository notifications for the authenticated user](https://docs.github.com/rest/activity/notifications#list-repository-notifications-for-the-authenticated-user) |
| `list_repos_starred_by_authenticated_user` | `GET /user/starred` | [List repositories starred by the authenticated user](https://docs.github.com/rest/activity/starring#list-repositories-starred-by-the-authenticated-user) |
| `list_repos_starred_by_user` | `GET /users/{username}/starred` | [List repositories starred by a user](https://docs.github.com/rest/activity/starring#list-repositories-starred-by-a-user) |
| `list_repos_watched_by_user` | `GET /users/{username}/subscriptions` | [List repositories watched by a user](https://docs.github.com/rest/activity/watching#list-repositories-watched-by-a-user) |
| `list_stargazers_for_repo` | `GET /repos/{owner}/{repo}/stargazers` | [List stargazers](https://docs.github.com/rest/activity/starring#list-stargazers) |
| `list_watched_repos_for_authenticated_user` | `GET /user/subscriptions` | [List repositories watched by the authenticated user](https://docs.github.com/rest/activity/watching#list-repositories-watched-by-the-authenticated-user) |
| `list_watchers_for_repo` | `GET /repos/{owner}/{repo}/subscribers` | [List watchers](https://docs.github.com/rest/activity/watching#list-watchers) |
| `mark_notifications_as_read` | `PUT /notifications` | [Mark notifications as read](https://docs.github.com/rest/activity/notifications#mark-notifications-as-read) |
| `mark_repo_notifications_as_read` | `PUT /repos/{owner}/{repo}/notifications` | [Mark repository notifications as read](https://docs.github.com/rest/activity/notifications#mark-repository-notifications-as-read) |
| `mark_thread_as_done` | `DELETE /notifications/threads/{thread_id}` | [Mark a thread as done](https://docs.github.com/rest/activity/notifications#mark-a-thread-as-done) |
| `mark_thread_as_read` | `PATCH /notifications/threads/{thread_id}` | [Mark a thread as read](https://docs.github.com/rest/activity/notifications#mark-a-thread-as-read) |
| `set_repo_subscription` | `PUT /repos/{owner}/{repo}/subscription` | [Set a repository subscription](https://docs.github.com/rest/activity/watching#set-a-repository-subscription) |
| `set_thread_subscription` | `PUT /notifications/threads/{thread_id}/subscription` | [Set a thread subscription](https://docs.github.com/rest/activity/notifications#set-a-thread-subscription) |
| `star_repo_for_authenticated_user` | `PUT /user/starred/{owner}/{repo}` | [Star a repository for the authenticated user](https://docs.github.com/rest/activity/starring#star-a-repository-for-the-authenticated-user) |
| `unstar_repo_for_authenticated_user` | `DELETE /user/starred/{owner}/{repo}` | [Unstar a repository for the authenticated user](https://docs.github.com/rest/activity/starring#unstar-a-repository-for-the-authenticated-user) |

## agent_automations

| Method | HTTP | Summary |
| --- | --- | --- |
| `attach_automation_tag` | `PUT /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}` | [Attach an automation tag](https://docs.github.com/rest/agent-automations/agent-automations#attach-an-automation-tag) |
| `create_repo_automation` | `POST /agents/repos/{owner}/{repo}/automations` | [Create an automation for a repository](https://docs.github.com/rest/agent-automations/agent-automations#create-an-automation-for-a-repository) |
| `create_repo_automation_tag` | `POST /agents/repos/{owner}/{repo}/automation-tags` | [Create an automation tag in a repository](https://docs.github.com/rest/agent-automations/agent-automations#create-an-automation-tag-in-a-repository) |
| `create_repo_automation_task` | `POST /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks` | [Run an automation](https://docs.github.com/rest/agent-automations/agent-automations#run-an-automation) |
| `delete_repo_automation` | `DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}` | [Delete an automation](https://docs.github.com/rest/agent-automations/agent-automations#delete-an-automation) |
| `delete_repo_automation_tag` | `DELETE /agents/repos/{owner}/{repo}/automation-tags/{tag_id}` | [Delete an automation tag in a repository](https://docs.github.com/rest/agent-automations/agent-automations#delete-an-automation-tag-in-a-repository) |
| `detach_automation_tag` | `DELETE /agents/repos/{owner}/{repo}/automations/{automation_id}/tags/{tag_id}` | [Detach an automation tag](https://docs.github.com/rest/agent-automations/agent-automations#detach-an-automation-tag) |
| `edit_repo_automation` | `PATCH /agents/repos/{owner}/{repo}/automations/{automation_id}` | [Update an automation](https://docs.github.com/rest/agent-automations/agent-automations#update-an-automation) |
| `get_automation_revision` | `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions/{revision_id}` | [Get an automation revision](https://docs.github.com/rest/agent-automations/agent-automations#get-an-automation-revision) |
| `get_repo_automation` | `GET /agents/repos/{owner}/{repo}/automations/{automation_id}` | [Get an automation](https://docs.github.com/rest/agent-automations/agent-automations#get-an-automation) |
| `get_repo_automation_configuration` | `GET /agents/repos/{owner}/{repo}/automations/configuration` | [Get repository automation configuration](https://docs.github.com/rest/agent-automations/agent-automations#get-repository-automation-configuration) |
| `get_repo_automation_tag` | `GET /agents/repos/{owner}/{repo}/automation-tags/{tag_id}` | [Get an automation tag in a repository](https://docs.github.com/rest/agent-automations/agent-automations#get-an-automation-tag-in-a-repository) |
| `list_automation_revisions` | `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/revisions` | [List revisions for an automation](https://docs.github.com/rest/agent-automations/agent-automations#list-revisions-for-an-automation) |
| `list_automations` | `GET /agents/automations` | [List automations for user](https://docs.github.com/rest/agent-automations/agent-automations#list-automations-for-user) |
| `list_available_repo_automation_tools` | `GET /agents/repos/{owner}/{repo}/automations/available-tools` | [List available automation tools for a repository](https://docs.github.com/rest/agent-automations/agent-automations#list-available-automation-tools-for-a-repository) |
| `list_available_repo_automation_triggers` | `GET /agents/repos/{owner}/{repo}/automations/available-triggers` | [List available automation triggers for a repository](https://docs.github.com/rest/agent-automations/agent-automations#list-available-automation-triggers-for-a-repository) |
| `list_repo_automation_tags` | `GET /agents/repos/{owner}/{repo}/automation-tags` | [List automation tags in a repository](https://docs.github.com/rest/agent-automations/agent-automations#list-automation-tags-in-a-repository) |
| `list_repo_automation_tasks` | `GET /agents/repos/{owner}/{repo}/automations/{automation_id}/tasks` | [List tasks for an automation in a repository](https://docs.github.com/rest/agent-automations/agent-automations#list-tasks-for-an-automation-in-a-repository) |
| `list_repo_automations` | `GET /agents/repos/{owner}/{repo}/automations` | [List automations for a repository](https://docs.github.com/rest/agent-automations/agent-automations#list-automations-for-a-repository) |
| `update_repo_automation_tag` | `PATCH /agents/repos/{owner}/{repo}/automation-tags/{tag_id}` | [Update an automation tag in a repository](https://docs.github.com/rest/agent-automations/agent-automations#update-an-automation-tag-in-a-repository) |

## agent_merge

| Method | HTTP | Summary |
| --- | --- | --- |
| `delete_agent_merge_enrollment` | `DELETE /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge` | [Disable Agent Merge for a pull request](https://docs.github.com/rest/pulls/agent-merge#disable-agent-merge-for-a-pull-request) |
| `get_agent_merge_enrollment` | `GET /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge` | [Get Agent Merge configuration for a pull request](https://docs.github.com/rest/pulls/agent-merge#get-agent-merge-configuration-for-a-pull-request) |
| `put_agent_merge_enrollment` | `PUT /agents/repos/{owner}/{repo}/pulls/{pull_number}/agent-merge` | [Update Agent Merge configuration for a pull request](https://docs.github.com/rest/pulls/agent-merge#update-agent-merge-configuration-for-a-pull-request) |

## agent_tasks

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_task_in_repo` | `POST /agents/repos/{owner}/{repo}/tasks` | [Start a task](https://docs.github.com/rest/agent-tasks/agent-tasks#start-a-task) |
| `get_task_by_id` | `GET /agents/tasks/{task_id}` | [Get a task by ID](https://docs.github.com/rest/agent-tasks/agent-tasks#get-a-task-by-id) |
| `get_task_by_repo_and_id` | `GET /agents/repos/{owner}/{repo}/tasks/{task_id}` | [Get a task by repo](https://docs.github.com/rest/agent-tasks/agent-tasks#get-a-task-by-repo) |
| `list_tasks` | `GET /agents/tasks` | [List tasks](https://docs.github.com/rest/agent-tasks/agent-tasks#list-tasks) |
| `list_tasks_for_repo` | `GET /agents/repos/{owner}/{repo}/tasks` | [List tasks for repository](https://docs.github.com/rest/agent-tasks/agent-tasks#list-tasks-for-repository) |

## agents

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_selected_repo_to_org_secret` | `PUT /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}` | [Add selected repository to an organization secret](https://docs.github.com/rest/agents/secrets#add-selected-repository-to-an-organization-secret) |
| `add_selected_repo_to_org_variable` | `PUT /orgs/{org}/agents/variables/{name}/repositories/{repository_id}` | [Add selected repository to an organization variable](https://docs.github.com/rest/agents/variables#add-selected-repository-to-an-organization-variable) |
| `create_or_update_org_secret` | `PUT /orgs/{org}/agents/secrets/{secret_name}` | [Create or update an organization secret](https://docs.github.com/rest/agents/secrets#create-or-update-an-organization-secret) |
| `create_or_update_repo_secret` | `PUT /repos/{owner}/{repo}/agents/secrets/{secret_name}` | [Create or update a repository secret](https://docs.github.com/rest/agents/secrets#create-or-update-a-repository-secret) |
| `create_org_variable` | `POST /orgs/{org}/agents/variables` | [Create an organization variable](https://docs.github.com/rest/agents/variables#create-an-organization-variable) |
| `create_repo_variable` | `POST /repos/{owner}/{repo}/agents/variables` | [Create a repository variable](https://docs.github.com/rest/agents/variables#create-a-repository-variable) |
| `delete_org_secret` | `DELETE /orgs/{org}/agents/secrets/{secret_name}` | [Delete an organization secret](https://docs.github.com/rest/agents/secrets#delete-an-organization-secret) |
| `delete_org_variable` | `DELETE /orgs/{org}/agents/variables/{name}` | [Delete an organization variable](https://docs.github.com/rest/agents/variables#delete-an-organization-variable) |
| `delete_repo_secret` | `DELETE /repos/{owner}/{repo}/agents/secrets/{secret_name}` | [Delete a repository secret](https://docs.github.com/rest/agents/secrets#delete-a-repository-secret) |
| `delete_repo_variable` | `DELETE /repos/{owner}/{repo}/agents/variables/{name}` | [Delete a repository variable](https://docs.github.com/rest/agents/variables#delete-a-repository-variable) |
| `get_org_public_key` | `GET /orgs/{org}/agents/secrets/public-key` | [Get an organization public key](https://docs.github.com/rest/agents/secrets#get-an-organization-public-key) |
| `get_org_secret` | `GET /orgs/{org}/agents/secrets/{secret_name}` | [Get an organization secret](https://docs.github.com/rest/agents/secrets#get-an-organization-secret) |
| `get_org_variable` | `GET /orgs/{org}/agents/variables/{name}` | [Get an organization variable](https://docs.github.com/rest/agents/variables#get-an-organization-variable) |
| `get_repo_public_key` | `GET /repos/{owner}/{repo}/agents/secrets/public-key` | [Get a repository public key](https://docs.github.com/rest/agents/secrets#get-a-repository-public-key) |
| `get_repo_secret` | `GET /repos/{owner}/{repo}/agents/secrets/{secret_name}` | [Get a repository secret](https://docs.github.com/rest/agents/secrets#get-a-repository-secret) |
| `get_repo_variable` | `GET /repos/{owner}/{repo}/agents/variables/{name}` | [Get a repository variable](https://docs.github.com/rest/agents/variables#get-a-repository-variable) |
| `list_org_secrets` | `GET /orgs/{org}/agents/secrets` | [List organization secrets](https://docs.github.com/rest/agents/secrets#list-organization-secrets) |
| `list_org_variables` | `GET /orgs/{org}/agents/variables` | [List organization variables](https://docs.github.com/rest/agents/variables#list-organization-variables) |
| `list_repo_organization_secrets` | `GET /repos/{owner}/{repo}/agents/organization-secrets` | [List repository organization secrets](https://docs.github.com/rest/agents/secrets#list-repository-organization-secrets) |
| `list_repo_organization_variables` | `GET /repos/{owner}/{repo}/agents/organization-variables` | [List repository organization variables](https://docs.github.com/rest/agents/variables#list-repository-organization-variables) |
| `list_repo_secrets` | `GET /repos/{owner}/{repo}/agents/secrets` | [List repository secrets](https://docs.github.com/rest/agents/secrets#list-repository-secrets) |
| `list_repo_variables` | `GET /repos/{owner}/{repo}/agents/variables` | [List repository variables](https://docs.github.com/rest/agents/variables#list-repository-variables) |
| `list_selected_repos_for_org_secret` | `GET /orgs/{org}/agents/secrets/{secret_name}/repositories` | [List selected repositories for an organization secret](https://docs.github.com/rest/agents/secrets#list-selected-repositories-for-an-organization-secret) |
| `list_selected_repos_for_org_variable` | `GET /orgs/{org}/agents/variables/{name}/repositories` | [List selected repositories for an organization variable](https://docs.github.com/rest/agents/variables#list-selected-repositories-for-an-organization-variable) |
| `remove_selected_repo_from_org_secret` | `DELETE /orgs/{org}/agents/secrets/{secret_name}/repositories/{repository_id}` | [Remove selected repository from an organization secret](https://docs.github.com/rest/agents/secrets#remove-selected-repository-from-an-organization-secret) |
| `remove_selected_repo_from_org_variable` | `DELETE /orgs/{org}/agents/variables/{name}/repositories/{repository_id}` | [Remove selected repository from an organization variable](https://docs.github.com/rest/agents/variables#remove-selected-repository-from-an-organization-variable) |
| `set_selected_repos_for_org_secret` | `PUT /orgs/{org}/agents/secrets/{secret_name}/repositories` | [Set selected repositories for an organization secret](https://docs.github.com/rest/agents/secrets#set-selected-repositories-for-an-organization-secret) |
| `set_selected_repos_for_org_variable` | `PUT /orgs/{org}/agents/variables/{name}/repositories` | [Set selected repositories for an organization variable](https://docs.github.com/rest/agents/variables#set-selected-repositories-for-an-organization-variable) |
| `update_org_variable` | `PATCH /orgs/{org}/agents/variables/{name}` | [Update an organization variable](https://docs.github.com/rest/agents/variables#update-an-organization-variable) |
| `update_repo_variable` | `PATCH /repos/{owner}/{repo}/agents/variables/{name}` | [Update a repository variable](https://docs.github.com/rest/agents/variables#update-a-repository-variable) |

## announcement_banners

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_announcement_banner_for_enterprise` | `GET /enterprises/{enterprise}/announcement` | [Get announcement banner for enterprise](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/enterprises#get-announcement-banner-for-enterprise) |
| `get_announcement_banner_for_org` | `GET /orgs/{org}/announcement` | [Get announcement banner for organization](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/organizations#get-announcement-banner-for-organization) |
| `remove_announcement_banner_for_enterprise` | `DELETE /enterprises/{enterprise}/announcement` | [Remove announcement banner from enterprise](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/enterprises#remove-announcement-banner-from-enterprise) |
| `remove_announcement_banner_for_org` | `DELETE /orgs/{org}/announcement` | [Remove announcement banner from organization](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/organizations#remove-announcement-banner-from-organization) |
| `set_announcement_banner_for_enterprise` | `PATCH /enterprises/{enterprise}/announcement` | [Set announcement banner for enterprise](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/enterprises#set-announcement-banner-for-enterprise) |
| `set_announcement_banner_for_org` | `PATCH /orgs/{org}/announcement` | [Set announcement banner for organization](https://docs.github.com/enterprise-cloud@latest/rest/announcement-banners/organizations#set-announcement-banner-for-organization) |

## api_insights

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_route_stats_by_actor` | `GET /orgs/{org}/insights/api/route-stats/{actor_type}/{actor_id}` | [Get route stats by actor](https://docs.github.com/rest/orgs/api-insights#get-route-stats-by-actor) |
| `get_subject_stats` | `GET /orgs/{org}/insights/api/subject-stats` | [Get subject stats](https://docs.github.com/rest/orgs/api-insights#get-subject-stats) |
| `get_summary_stats` | `GET /orgs/{org}/insights/api/summary-stats` | [Get summary stats](https://docs.github.com/rest/orgs/api-insights#get-summary-stats) |
| `get_summary_stats_by_actor` | `GET /orgs/{org}/insights/api/summary-stats/{actor_type}/{actor_id}` | [Get summary stats by actor](https://docs.github.com/rest/orgs/api-insights#get-summary-stats-by-actor) |
| `get_summary_stats_by_user` | `GET /orgs/{org}/insights/api/summary-stats/users/{user_id}` | [Get summary stats by user](https://docs.github.com/rest/orgs/api-insights#get-summary-stats-by-user) |
| `get_time_stats` | `GET /orgs/{org}/insights/api/time-stats` | [Get time stats](https://docs.github.com/rest/orgs/api-insights#get-time-stats) |
| `get_time_stats_by_actor` | `GET /orgs/{org}/insights/api/time-stats/{actor_type}/{actor_id}` | [Get time stats by actor](https://docs.github.com/rest/orgs/api-insights#get-time-stats-by-actor) |
| `get_time_stats_by_user` | `GET /orgs/{org}/insights/api/time-stats/users/{user_id}` | [Get time stats by user](https://docs.github.com/rest/orgs/api-insights#get-time-stats-by-user) |
| `get_user_stats` | `GET /orgs/{org}/insights/api/user-stats/{user_id}` | [Get user stats](https://docs.github.com/rest/orgs/api-insights#get-user-stats) |

## apps

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_repo_to_installation_for_authenticated_user` | `PUT /user/installations/{installation_id}/repositories/{repository_id}` | [Add a repository to an app installation](https://docs.github.com/rest/apps/installations#add-a-repository-to-an-app-installation) |
| `check_token` | `POST /applications/{client_id}/token` | [Check a token](https://docs.github.com/rest/apps/oauth-applications#check-a-token) |
| `create_from_manifest` | `POST /app-manifests/{code}/conversions` | [Create a GitHub App from a manifest](https://docs.github.com/rest/apps/apps#create-a-github-app-from-a-manifest) |
| `create_installation_access_token` | `POST /app/installations/{installation_id}/access_tokens` | [Create an installation access token for an app](https://docs.github.com/rest/apps/apps#create-an-installation-access-token-for-an-app) |
| `delete_authorization` | `DELETE /applications/{client_id}/grant` | [Delete an app authorization](https://docs.github.com/rest/apps/oauth-applications#delete-an-app-authorization) |
| `delete_installation` | `DELETE /app/installations/{installation_id}` | [Delete an installation for the authenticated app](https://docs.github.com/rest/apps/apps#delete-an-installation-for-the-authenticated-app) |
| `delete_token` | `DELETE /applications/{client_id}/token` | [Delete an app token](https://docs.github.com/rest/apps/oauth-applications#delete-an-app-token) |
| `get_authenticated` | `GET /app` | [Get the authenticated app](https://docs.github.com/rest/apps/apps#get-the-authenticated-app) |
| `get_by_slug` | `GET /apps/{app_slug}` | [Get an app](https://docs.github.com/rest/apps/apps#get-an-app) |
| `get_enterprise_installation` | `GET /enterprises/{enterprise}/installation` | [Get an enterprise installation for the authenticated app](https://docs.github.com/enterprise-cloud@latest/rest/apps/apps#get-an-enterprise-installation-for-the-authenticated-app) |
| `get_installation` | `GET /app/installations/{installation_id}` | [Get an installation for the authenticated app](https://docs.github.com/rest/apps/apps#get-an-installation-for-the-authenticated-app) |
| `get_org_installation` | `GET /orgs/{org}/installation` | [Get an organization installation for the authenticated app](https://docs.github.com/rest/apps/apps#get-an-organization-installation-for-the-authenticated-app) |
| `get_repo_installation` | `GET /repos/{owner}/{repo}/installation` | [Get a repository installation for the authenticated app](https://docs.github.com/rest/apps/apps#get-a-repository-installation-for-the-authenticated-app) |
| `get_subscription_plan_for_account` | `GET /marketplace_listing/accounts/{account_id}` | [Get a subscription plan for an account](https://docs.github.com/rest/apps/marketplace#get-a-subscription-plan-for-an-account) |
| `get_subscription_plan_for_account_stubbed` | `GET /marketplace_listing/stubbed/accounts/{account_id}` | [Get a subscription plan for an account (stubbed)](https://docs.github.com/rest/apps/marketplace#get-a-subscription-plan-for-an-account-stubbed) |
| `get_user_installation` | `GET /users/{username}/installation` | [Get a user installation for the authenticated app](https://docs.github.com/rest/apps/apps#get-a-user-installation-for-the-authenticated-app) |
| `get_webhook_config_for_app` | `GET /app/hook/config` | [Get a webhook configuration for an app](https://docs.github.com/rest/apps/webhooks#get-a-webhook-configuration-for-an-app) |
| `get_webhook_delivery` | `GET /app/hook/deliveries/{delivery_id}` | [Get a delivery for an app webhook](https://docs.github.com/rest/apps/webhooks#get-a-delivery-for-an-app-webhook) |
| `list_accounts_for_plan` | `GET /marketplace_listing/plans/{plan_id}/accounts` | [List accounts for a plan](https://docs.github.com/rest/apps/marketplace#list-accounts-for-a-plan) |
| `list_accounts_for_plan_stubbed` | `GET /marketplace_listing/stubbed/plans/{plan_id}/accounts` | [List accounts for a plan (stubbed)](https://docs.github.com/rest/apps/marketplace#list-accounts-for-a-plan-stubbed) |
| `list_installation_repos_for_authenticated_user` | `GET /user/installations/{installation_id}/repositories` | [List repositories accessible to the user access token](https://docs.github.com/rest/apps/installations#list-repositories-accessible-to-the-user-access-token) |
| `list_installation_requests_for_authenticated_app` | `GET /app/installation-requests` | [List installation requests for the authenticated app](https://docs.github.com/rest/apps/apps#list-installation-requests-for-the-authenticated-app) |
| `list_installations` | `GET /app/installations` | [List installations for the authenticated app](https://docs.github.com/rest/apps/apps#list-installations-for-the-authenticated-app) |
| `list_installations_for_authenticated_user` | `GET /user/installations` | [List app installations accessible to the user access token](https://docs.github.com/rest/apps/installations#list-app-installations-accessible-to-the-user-access-token) |
| `list_plans` | `GET /marketplace_listing/plans` | [List plans](https://docs.github.com/rest/apps/marketplace#list-plans) |
| `list_plans_stubbed` | `GET /marketplace_listing/stubbed/plans` | [List plans (stubbed)](https://docs.github.com/rest/apps/marketplace#list-plans-stubbed) |
| `list_repos_accessible_to_installation` | `GET /installation/repositories` | [List repositories accessible to the app installation](https://docs.github.com/rest/apps/installations#list-repositories-accessible-to-the-app-installation) |
| `list_subscriptions_for_authenticated_user` | `GET /user/marketplace_purchases` | [List subscriptions for the authenticated user](https://docs.github.com/rest/apps/marketplace#list-subscriptions-for-the-authenticated-user) |
| `list_subscriptions_for_authenticated_user_stubbed` | `GET /user/marketplace_purchases/stubbed` | [List subscriptions for the authenticated user (stubbed)](https://docs.github.com/rest/apps/marketplace#list-subscriptions-for-the-authenticated-user-stubbed) |
| `list_webhook_deliveries` | `GET /app/hook/deliveries` | [List deliveries for an app webhook](https://docs.github.com/rest/apps/webhooks#list-deliveries-for-an-app-webhook) |
| `redeliver_webhook_delivery` | `POST /app/hook/deliveries/{delivery_id}/attempts` | [Redeliver a delivery for an app webhook](https://docs.github.com/rest/apps/webhooks#redeliver-a-delivery-for-an-app-webhook) |
| `remove_repo_from_installation_for_authenticated_user` | `DELETE /user/installations/{installation_id}/repositories/{repository_id}` | [Remove a repository from an app installation](https://docs.github.com/rest/apps/installations#remove-a-repository-from-an-app-installation) |
| `reset_token` | `PATCH /applications/{client_id}/token` | [Reset a token](https://docs.github.com/rest/apps/oauth-applications#reset-a-token) |
| `revoke_installation_access_token` | `DELETE /installation/token` | [Revoke an installation access token](https://docs.github.com/rest/apps/installations#revoke-an-installation-access-token) |
| `scope_token` | `POST /applications/{client_id}/token/scoped` | [Create a scoped access token](https://docs.github.com/rest/apps/apps#create-a-scoped-access-token) |
| `suspend_installation` | `PUT /app/installations/{installation_id}/suspended` | [Suspend an app installation](https://docs.github.com/rest/apps/apps#suspend-an-app-installation) |
| `unsuspend_installation` | `DELETE /app/installations/{installation_id}/suspended` | [Unsuspend an app installation](https://docs.github.com/rest/apps/apps#unsuspend-an-app-installation) |
| `update_webhook_config_for_app` | `PATCH /app/hook/config` | [Update a webhook configuration for an app](https://docs.github.com/rest/apps/webhooks#update-a-webhook-configuration-for-an-app) |

## billing

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_resource_to_cost_center` | `POST /enterprises/{enterprise}/settings/billing/cost-centers/{cost_center_id}/resource` | [Add resources to a cost center](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#add-resources-to-a-cost-center) |
| `create_budget` | `POST /enterprises/{enterprise}/settings/billing/budgets` | [Create a budget](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#create-a-budget) |
| `create_cost_center` | `POST /enterprises/{enterprise}/settings/billing/cost-centers` | [Create a new cost center](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#create-a-new-cost-center) |
| `create_organization_budget` | `POST /organizations/{org}/settings/billing/budgets` | [Create a budget for an organization](https://docs.github.com/rest/billing/budgets#create-a-budget-for-an-organization) |
| `create_usage_report_export` | `POST /enterprises/{enterprise}/settings/billing/reports` | [Create a usage report export](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage-reports#create-a-usage-report-export) |
| `delete_budget` | `DELETE /enterprises/{enterprise}/settings/billing/budgets/{budget_id}` | [Delete a budget](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#delete-a-budget) |
| `delete_budget_org` | `DELETE /organizations/{org}/settings/billing/budgets/{budget_id}` | [Delete a budget for an organization](https://docs.github.com/rest/billing/budgets#delete-a-budget-for-an-organization) |
| `delete_cost_center` | `DELETE /enterprises/{enterprise}/settings/billing/cost-centers/{cost_center_id}` | [Delete a cost center](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#delete-a-cost-center) |
| `get_all_budgets` | `GET /enterprises/{enterprise}/settings/billing/budgets` | [Get all budgets](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#get-all-budgets) |
| `get_all_budgets_org` | `GET /organizations/{org}/settings/billing/budgets` | [Get all budgets for an organization](https://docs.github.com/rest/billing/budgets#get-all-budgets-for-an-organization) |
| `get_all_cost_centers` | `GET /enterprises/{enterprise}/settings/billing/cost-centers` | [Get all cost centers for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#get-all-cost-centers-for-an-enterprise) |
| `get_budget` | `GET /enterprises/{enterprise}/settings/billing/budgets/{budget_id}` | [Get a budget by ID](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#get-a-budget-by-id) |
| `get_budget_org` | `GET /organizations/{org}/settings/billing/budgets/{budget_id}` | [Get a budget by ID for an organization](https://docs.github.com/rest/billing/budgets#get-a-budget-by-id-for-an-organization) |
| `get_budget_user_states` | `GET /enterprises/{enterprise}/settings/billing/budgets/{budget_id}/user-states` | [Get user states for a multi-user budget](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#get-user-states-for-a-multi-user-budget) |
| `get_cost_center` | `GET /enterprises/{enterprise}/settings/billing/cost-centers/{cost_center_id}` | [Get a cost center by ID](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#get-a-cost-center-by-id) |
| `get_cost_center_membership` | `GET /enterprises/{enterprise}/settings/billing/cost-centers/memberships` | [Get cost center membership for a resource](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#get-cost-center-membership-for-a-resource) |
| `get_github_advanced_security_billing_ghe` | `GET /enterprises/{enterprise}/settings/billing/advanced-security` | [Get GitHub Advanced Security active committers for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#get-github-advanced-security-active-committers-for-an-enterprise) |
| `get_github_advanced_security_billing_org` | `GET /orgs/{org}/settings/billing/advanced-security` | [Get GitHub Advanced Security active committers for an organization](https://docs.github.com/enterprise-cloud@latest/rest/billing/billing#get-github-advanced-security-active-committers-for-an-organization) |
| `get_github_billing_ai_credit_usage_report_ghe` | `GET /enterprises/{enterprise}/settings/billing/ai_credit/usage` | [Get billing AI credit usage report for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage#get-billing-ai-credit-usage-report-for-an-enterprise) |
| `get_github_billing_ai_credit_usage_report_org` | `GET /organizations/{org}/settings/billing/ai_credit/usage` | [Get billing AI credit usage report for an organization](https://docs.github.com/rest/billing/usage#get-billing-ai-credit-usage-report-for-an-organization) |
| `get_github_billing_ai_credit_usage_report_user` | `GET /users/{username}/settings/billing/ai_credit/usage` | [Get billing AI credit usage report for a user](https://docs.github.com/rest/billing/usage#get-billing-ai-credit-usage-report-for-a-user) |
| `get_github_billing_premium_request_usage_report_ghe` | `GET /enterprises/{enterprise}/settings/billing/premium_request/usage` | [Get billing premium request usage report for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage#get-billing-premium-request-usage-report-for-an-enterprise) |
| `get_github_billing_premium_request_usage_report_org` | `GET /organizations/{org}/settings/billing/premium_request/usage` | [Get billing premium request usage report for an organization](https://docs.github.com/rest/billing/usage#get-billing-premium-request-usage-report-for-an-organization) |
| `get_github_billing_premium_request_usage_report_user` | `GET /users/{username}/settings/billing/premium_request/usage` | [Get billing premium request usage report for a user](https://docs.github.com/rest/billing/usage#get-billing-premium-request-usage-report-for-a-user) |
| `get_github_billing_usage_report_ghe` | `GET /enterprises/{enterprise}/settings/billing/usage` | [Get billing usage report for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage#get-billing-usage-report-for-an-enterprise) |
| `get_github_billing_usage_report_org` | `GET /organizations/{org}/settings/billing/usage` | [Get billing usage report for an organization](https://docs.github.com/rest/billing/usage#get-billing-usage-report-for-an-organization) |
| `get_github_billing_usage_report_user` | `GET /users/{username}/settings/billing/usage` | [Get billing usage report for a user](https://docs.github.com/rest/billing/usage#get-billing-usage-report-for-a-user) |
| `get_github_billing_usage_summary_report_ghe` | `GET /enterprises/{enterprise}/settings/billing/usage/summary` | [Get billing usage summary for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage#get-billing-usage-summary-for-an-enterprise) |
| `get_github_billing_usage_summary_report_org` | `GET /organizations/{org}/settings/billing/usage/summary` | [Get billing usage summary for an organization](https://docs.github.com/rest/billing/usage#get-billing-usage-summary-for-an-organization) |
| `get_github_billing_usage_summary_report_user` | `GET /users/{username}/settings/billing/usage/summary` | [Get billing usage summary for a user](https://docs.github.com/rest/billing/usage#get-billing-usage-summary-for-a-user) |
| `get_usage_report_export` | `GET /enterprises/{enterprise}/settings/billing/reports/{report_id}` | [Get a usage report export](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage-reports#get-a-usage-report-export) |
| `list_usage_report_exports` | `GET /enterprises/{enterprise}/settings/billing/reports` | [List usage report exports](https://docs.github.com/enterprise-cloud@latest/rest/billing/usage-reports#list-usage-report-exports) |
| `remove_resource_from_cost_center` | `DELETE /enterprises/{enterprise}/settings/billing/cost-centers/{cost_center_id}/resource` | [Remove resources from a cost center](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#remove-resources-from-a-cost-center) |
| `update_budget` | `PATCH /enterprises/{enterprise}/settings/billing/budgets/{budget_id}` | [Update a budget](https://docs.github.com/enterprise-cloud@latest/rest/billing/budgets#update-a-budget) |
| `update_budget_org` | `PATCH /organizations/{org}/settings/billing/budgets/{budget_id}` | [Update a budget for an organization](https://docs.github.com/rest/billing/budgets#update-a-budget-for-an-organization) |
| `update_cost_center` | `PATCH /enterprises/{enterprise}/settings/billing/cost-centers/{cost_center_id}` | [Update a cost center](https://docs.github.com/enterprise-cloud@latest/rest/billing/cost-centers#update-a-cost-center) |

## campaigns

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_campaign` | `POST /orgs/{org}/campaigns` | [Create a campaign for an organization](https://docs.github.com/rest/campaigns/campaigns#create-a-campaign-for-an-organization) |
| `delete_campaign` | `DELETE /orgs/{org}/campaigns/{campaign_number}` | [Delete a campaign for an organization](https://docs.github.com/rest/campaigns/campaigns#delete-a-campaign-for-an-organization) |
| `get_campaign_summary` | `GET /orgs/{org}/campaigns/{campaign_number}` | [Get a campaign for an organization](https://docs.github.com/rest/campaigns/campaigns#get-a-campaign-for-an-organization) |
| `list_org_campaigns` | `GET /orgs/{org}/campaigns` | [List campaigns for an organization](https://docs.github.com/rest/campaigns/campaigns#list-campaigns-for-an-organization) |
| `update_campaign` | `PATCH /orgs/{org}/campaigns/{campaign_number}` | [Update a campaign](https://docs.github.com/rest/campaigns/campaigns#update-a-campaign) |

## checks

| Method | HTTP | Summary |
| --- | --- | --- |
| `create` | `POST /repos/{owner}/{repo}/check-runs` | [Create a check run](https://docs.github.com/rest/checks/runs#create-a-check-run) |
| `create_suite` | `POST /repos/{owner}/{repo}/check-suites` | [Create a check suite](https://docs.github.com/rest/checks/suites#create-a-check-suite) |
| `get` | `GET /repos/{owner}/{repo}/check-runs/{check_run_id}` | [Get a check run](https://docs.github.com/rest/checks/runs#get-a-check-run) |
| `get_suite` | `GET /repos/{owner}/{repo}/check-suites/{check_suite_id}` | [Get a check suite](https://docs.github.com/rest/checks/suites#get-a-check-suite) |
| `list_annotations` | `GET /repos/{owner}/{repo}/check-runs/{check_run_id}/annotations` | [List check run annotations](https://docs.github.com/rest/checks/runs#list-check-run-annotations) |
| `list_for_ref` | `GET /repos/{owner}/{repo}/commits/{ref}/check-runs` | [List check runs for a Git reference](https://docs.github.com/rest/checks/runs#list-check-runs-for-a-git-reference) |
| `list_for_suite` | `GET /repos/{owner}/{repo}/check-suites/{check_suite_id}/check-runs` | [List check runs in a check suite](https://docs.github.com/rest/checks/runs#list-check-runs-in-a-check-suite) |
| `list_suites_for_ref` | `GET /repos/{owner}/{repo}/commits/{ref}/check-suites` | [List check suites for a Git reference](https://docs.github.com/rest/checks/suites#list-check-suites-for-a-git-reference) |
| `rerequest_run` | `POST /repos/{owner}/{repo}/check-runs/{check_run_id}/rerequest` | [Rerequest a check run](https://docs.github.com/rest/checks/runs#rerequest-a-check-run) |
| `rerequest_suite` | `POST /repos/{owner}/{repo}/check-suites/{check_suite_id}/rerequest` | [Rerequest a check suite](https://docs.github.com/rest/checks/suites#rerequest-a-check-suite) |
| `set_suites_preferences` | `PATCH /repos/{owner}/{repo}/check-suites/preferences` | [Update repository preferences for check suites](https://docs.github.com/rest/checks/suites#update-repository-preferences-for-check-suites) |
| `update` | `PATCH /repos/{owner}/{repo}/check-runs/{check_run_id}` | [Update a check run](https://docs.github.com/rest/checks/runs#update-a-check-run) |

## classroom

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_a_classroom` | `GET /classrooms/{classroom_id}` | [Closed - Get a classroom *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---get-a-classroom) |
| `get_an_assignment` | `GET /assignments/{assignment_id}` | [Closed - Get an assignment *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---get-an-assignment) |
| `get_assignment_grades` | `GET /assignments/{assignment_id}/grades` | [Closed - Get assignment grades *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---get-assignment-grades) |
| `list_accepted_assignments_for_an_assignment` | `GET /assignments/{assignment_id}/accepted_assignments` | [Closed - List accepted assignments for an assignment *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---list-accepted-assignments-for-an-assignment) |
| `list_assignments_for_a_classroom` | `GET /classrooms/{classroom_id}/assignments` | [Closed - List assignments for a classroom *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---list-assignments-for-a-classroom) |
| `list_classrooms` | `GET /classrooms` | [Closed - List classrooms *(deprecated)*](https://docs.github.com/rest/classroom/classroom#closed---list-classrooms) |

## code_quality

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_finding` | `GET /repos/{owner}/{repo}/code-quality/findings/{finding_number}` | [Get a code quality finding](https://docs.github.com/rest/code-quality/code-quality#get-a-code-quality-finding) |
| `get_setup` | `GET /repos/{owner}/{repo}/code-quality/setup` | [Get a code quality setup configuration](https://docs.github.com/rest/code-quality/code-quality#get-a-code-quality-setup-configuration) |
| `list_findings_for_repo` | `GET /repos/{owner}/{repo}/code-quality/findings` | [List code quality findings for a repository](https://docs.github.com/rest/code-quality/code-quality#list-code-quality-findings-for-a-repository) |
| `update_setup` | `PATCH /repos/{owner}/{repo}/code-quality/setup` | [Update a code quality setup configuration](https://docs.github.com/rest/code-quality/code-quality#update-a-code-quality-setup-configuration) |

## code_scanning

| Method | HTTP | Summary |
| --- | --- | --- |
| `commit_autofix` | `POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix/commits` | [Commit an autofix for a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#commit-an-autofix-for-a-code-scanning-alert) |
| `create_autofix` | `POST /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix` | [Create an autofix for a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#create-an-autofix-for-a-code-scanning-alert) |
| `create_variant_analysis` | `POST /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses` | [Create a CodeQL variant analysis](https://docs.github.com/rest/code-scanning/code-scanning#create-a-codeql-variant-analysis) |
| `delete_analysis` | `DELETE /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}` | [Delete a code scanning analysis from a repository](https://docs.github.com/rest/code-scanning/code-scanning#delete-a-code-scanning-analysis-from-a-repository) |
| `delete_codeql_database` | `DELETE /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}` | [Delete a CodeQL database](https://docs.github.com/rest/code-scanning/code-scanning#delete-a-codeql-database) |
| `get_ai_scan_enablement` | `GET /repos/{owner}/{repo}/code-scanning/ai-scan` | [Get AI Scan enablement for a repository](https://docs.github.com/rest/code-scanning/code-scanning#get-ai-scan-enablement-for-a-repository) |
| `get_ai_scan_enablement_for_org` | `GET /orgs/{org}/code-scanning/ai-scan` | [Get the AI Scan setting for an organization](https://docs.github.com/rest/code-scanning/code-scanning#get-the-ai-scan-setting-for-an-organization) |
| `get_alert` | `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}` | [Get a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#get-a-code-scanning-alert) |
| `get_analysis` | `GET /repos/{owner}/{repo}/code-scanning/analyses/{analysis_id}` | [Get a code scanning analysis for a repository](https://docs.github.com/rest/code-scanning/code-scanning#get-a-code-scanning-analysis-for-a-repository) |
| `get_autofix` | `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/autofix` | [Get the status of an autofix for a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#get-the-status-of-an-autofix-for-a-code-scanning-alert) |
| `get_codeql_database` | `GET /repos/{owner}/{repo}/code-scanning/codeql/databases/{language}` | [Get a CodeQL database for a repository](https://docs.github.com/rest/code-scanning/code-scanning#get-a-codeql-database-for-a-repository) |
| `get_default_setup` | `GET /repos/{owner}/{repo}/code-scanning/default-setup` | [Get a code scanning default setup configuration](https://docs.github.com/rest/code-scanning/code-scanning#get-a-code-scanning-default-setup-configuration) |
| `get_dismissal_request_for_repo` | `GET /repos/{owner}/{repo}/dismissal-requests/code-scanning/{alert_number}` | [Get a dismissal request for a code scanning alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/code-scanning/alert-dismissal-requests#get-a-dismissal-request-for-a-code-scanning-alert-for-a-repository) |
| `get_sarif` | `GET /repos/{owner}/{repo}/code-scanning/sarifs/{sarif_id}` | [Get information about a SARIF upload](https://docs.github.com/rest/code-scanning/code-scanning#get-information-about-a-sarif-upload) |
| `get_variant_analysis` | `GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}` | [Get the summary of a CodeQL variant analysis](https://docs.github.com/rest/code-scanning/code-scanning#get-the-summary-of-a-codeql-variant-analysis) |
| `get_variant_analysis_repo_task` | `GET /repos/{owner}/{repo}/code-scanning/codeql/variant-analyses/{codeql_variant_analysis_id}/repos/{repo_owner}/{repo_name}` | [Get the analysis status of a repository in a CodeQL variant analysis](https://docs.github.com/rest/code-scanning/code-scanning#get-the-analysis-status-of-a-repository-in-a-codeql-variant-analysis) |
| `list_alert_instances` | `GET /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}/instances` | [List instances of a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#list-instances-of-a-code-scanning-alert) |
| `list_alerts_for_enterprise` | `GET /enterprises/{enterprise}/code-scanning/alerts` | [List code scanning alerts for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/code-scanning/code-scanning#list-code-scanning-alerts-for-an-enterprise) |
| `list_alerts_for_org` | `GET /orgs/{org}/code-scanning/alerts` | [List code scanning alerts for an organization](https://docs.github.com/rest/code-scanning/code-scanning#list-code-scanning-alerts-for-an-organization) |
| `list_alerts_for_repo` | `GET /repos/{owner}/{repo}/code-scanning/alerts` | [List code scanning alerts for a repository](https://docs.github.com/rest/code-scanning/code-scanning#list-code-scanning-alerts-for-a-repository) |
| `list_codeql_databases` | `GET /repos/{owner}/{repo}/code-scanning/codeql/databases` | [List CodeQL databases for a repository](https://docs.github.com/rest/code-scanning/code-scanning#list-codeql-databases-for-a-repository) |
| `list_dismissal_requests_for_repo` | `GET /repos/{owner}/{repo}/dismissal-requests/code-scanning` | [List dismissal requests for code scanning alerts for a repository](https://docs.github.com/enterprise-cloud@latest/rest/code-scanning/alert-dismissal-requests#list-dismissal-requests-for-code-scanning-alerts-for-a-repository) |
| `list_org_dismissal_requests` | `GET /orgs/{org}/dismissal-requests/code-scanning` | [List dismissal requests for code scanning alerts for an organization](https://docs.github.com/enterprise-cloud@latest/rest/code-scanning/alert-dismissal-requests#list-dismissal-requests-for-code-scanning-alerts-for-an-organization) |
| `list_recent_analyses` | `GET /repos/{owner}/{repo}/code-scanning/analyses` | [List code scanning analyses for a repository](https://docs.github.com/rest/code-scanning/code-scanning#list-code-scanning-analyses-for-a-repository) |
| `review_dismissal_request_for_repo` | `PATCH /repos/{owner}/{repo}/dismissal-requests/code-scanning/{alert_number}` | [Review a dismissal request for a code scanning alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/code-scanning/alert-dismissal-requests#review-a-dismissal-request-for-a-code-scanning-alert-for-a-repository) |
| `update_ai_scan_enablement` | `PATCH /repos/{owner}/{repo}/code-scanning/ai-scan` | [Update AI Scan enablement for a repository](https://docs.github.com/rest/code-scanning/code-scanning#update-ai-scan-enablement-for-a-repository) |
| `update_ai_scan_enablement_for_org` | `PATCH /orgs/{org}/code-scanning/ai-scan` | [Update the AI Scan setting for an organization](https://docs.github.com/rest/code-scanning/code-scanning#update-the-ai-scan-setting-for-an-organization) |
| `update_alert` | `PATCH /repos/{owner}/{repo}/code-scanning/alerts/{alert_number}` | [Update a code scanning alert](https://docs.github.com/rest/code-scanning/code-scanning#update-a-code-scanning-alert) |
| `update_default_setup` | `PATCH /repos/{owner}/{repo}/code-scanning/default-setup` | [Update a code scanning default setup configuration](https://docs.github.com/rest/code-scanning/code-scanning#update-a-code-scanning-default-setup-configuration) |
| `upload_sarif` | `POST /repos/{owner}/{repo}/code-scanning/sarifs` | [Upload an analysis as SARIF data](https://docs.github.com/rest/code-scanning/code-scanning#upload-an-analysis-as-sarif-data) |

## code_security

| Method | HTTP | Summary |
| --- | --- | --- |
| `attach_configuration` | `POST /orgs/{org}/code-security/configurations/{configuration_id}/attach` | [Attach a configuration to repositories](https://docs.github.com/rest/code-security/configurations#attach-a-configuration-to-repositories) |
| `attach_enterprise_configuration` | `POST /enterprises/{enterprise}/code-security/configurations/{configuration_id}/attach` | [Attach an enterprise configuration to repositories](https://docs.github.com/rest/code-security/configurations#attach-an-enterprise-configuration-to-repositories) |
| `create_configuration` | `POST /orgs/{org}/code-security/configurations` | [Create a code security configuration](https://docs.github.com/rest/code-security/configurations#create-a-code-security-configuration) |
| `create_configuration_for_enterprise` | `POST /enterprises/{enterprise}/code-security/configurations` | [Create a code security configuration for an enterprise](https://docs.github.com/rest/code-security/configurations#create-a-code-security-configuration-for-an-enterprise) |
| `delete_configuration` | `DELETE /orgs/{org}/code-security/configurations/{configuration_id}` | [Delete a code security configuration](https://docs.github.com/rest/code-security/configurations#delete-a-code-security-configuration) |
| `delete_configuration_for_enterprise` | `DELETE /enterprises/{enterprise}/code-security/configurations/{configuration_id}` | [Delete a code security configuration for an enterprise](https://docs.github.com/rest/code-security/configurations#delete-a-code-security-configuration-for-an-enterprise) |
| `detach_configuration` | `DELETE /orgs/{org}/code-security/configurations/detach` | [Detach configurations from repositories](https://docs.github.com/rest/code-security/configurations#detach-configurations-from-repositories) |
| `get_configuration` | `GET /orgs/{org}/code-security/configurations/{configuration_id}` | [Get a code security configuration](https://docs.github.com/rest/code-security/configurations#get-a-code-security-configuration) |
| `get_configuration_for_repository` | `GET /repos/{owner}/{repo}/code-security-configuration` | [Get the code security configuration associated with a repository](https://docs.github.com/rest/code-security/configurations#get-the-code-security-configuration-associated-with-a-repository) |
| `get_configurations_for_enterprise` | `GET /enterprises/{enterprise}/code-security/configurations` | [Get code security configurations for an enterprise](https://docs.github.com/rest/code-security/configurations#get-code-security-configurations-for-an-enterprise) |
| `get_configurations_for_org` | `GET /orgs/{org}/code-security/configurations` | [Get code security configurations for an organization](https://docs.github.com/rest/code-security/configurations#get-code-security-configurations-for-an-organization) |
| `get_default_configurations` | `GET /orgs/{org}/code-security/configurations/defaults` | [Get default code security configurations](https://docs.github.com/rest/code-security/configurations#get-default-code-security-configurations) |
| `get_default_configurations_for_enterprise` | `GET /enterprises/{enterprise}/code-security/configurations/defaults` | [Get default code security configurations for an enterprise](https://docs.github.com/rest/code-security/configurations#get-default-code-security-configurations-for-an-enterprise) |
| `get_repositories_for_configuration` | `GET /orgs/{org}/code-security/configurations/{configuration_id}/repositories` | [Get repositories associated with a code security configuration](https://docs.github.com/rest/code-security/configurations#get-repositories-associated-with-a-code-security-configuration) |
| `get_repositories_for_enterprise_configuration` | `GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}/repositories` | [Get repositories associated with an enterprise code security configuration](https://docs.github.com/rest/code-security/configurations#get-repositories-associated-with-an-enterprise-code-security-configuration) |
| `get_single_configuration_for_enterprise` | `GET /enterprises/{enterprise}/code-security/configurations/{configuration_id}` | [Retrieve a code security configuration of an enterprise](https://docs.github.com/rest/code-security/configurations#retrieve-a-code-security-configuration-of-an-enterprise) |
| `set_configuration_as_default` | `PUT /orgs/{org}/code-security/configurations/{configuration_id}/defaults` | [Set a code security configuration as a default for an organization](https://docs.github.com/rest/code-security/configurations#set-a-code-security-configuration-as-a-default-for-an-organization) |
| `set_configuration_as_default_for_enterprise` | `PUT /enterprises/{enterprise}/code-security/configurations/{configuration_id}/defaults` | [Set a code security configuration as a default for an enterprise](https://docs.github.com/rest/code-security/configurations#set-a-code-security-configuration-as-a-default-for-an-enterprise) |
| `update_configuration` | `PATCH /orgs/{org}/code-security/configurations/{configuration_id}` | [Update a code security configuration](https://docs.github.com/rest/code-security/configurations#update-a-code-security-configuration) |
| `update_enterprise_configuration` | `PATCH /enterprises/{enterprise}/code-security/configurations/{configuration_id}` | [Update a custom code security configuration for an enterprise](https://docs.github.com/rest/code-security/configurations#update-a-custom-code-security-configuration-for-an-enterprise) |

## codes_of_conduct

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_all_codes_of_conduct` | `GET /codes_of_conduct` | [Get all codes of conduct](https://docs.github.com/rest/codes-of-conduct/codes-of-conduct#get-all-codes-of-conduct) |
| `get_conduct_code` | `GET /codes_of_conduct/{key}` | [Get a code of conduct](https://docs.github.com/rest/codes-of-conduct/codes-of-conduct#get-a-code-of-conduct) |

## codespaces

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_repository_for_secret_for_authenticated_user` | `PUT /user/codespaces/secrets/{secret_name}/repositories/{repository_id}` | [Add a selected repository to a user secret](https://docs.github.com/rest/codespaces/secrets#add-a-selected-repository-to-a-user-secret) |
| `add_selected_repo_to_org_secret` | `PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}` | [Add selected repository to an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#add-selected-repository-to-an-organization-secret) |
| `check_permissions_for_devcontainer` | `GET /repos/{owner}/{repo}/codespaces/permissions_check` | [Check if permissions defined by a devcontainer have been accepted by the authenticated user](https://docs.github.com/rest/codespaces/codespaces#check-if-permissions-defined-by-a-devcontainer-have-been-accepted-by-the-authenticated-user) |
| `codespace_machines_for_authenticated_user` | `GET /user/codespaces/{codespace_name}/machines` | [List machine types for a codespace](https://docs.github.com/rest/codespaces/machines#list-machine-types-for-a-codespace) |
| `create_for_authenticated_user` | `POST /user/codespaces` | [Create a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#create-a-codespace-for-the-authenticated-user) |
| `create_or_update_org_secret` | `PUT /orgs/{org}/codespaces/secrets/{secret_name}` | [Create or update an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#create-or-update-an-organization-secret) |
| `create_or_update_repo_secret` | `PUT /repos/{owner}/{repo}/codespaces/secrets/{secret_name}` | [Create or update a repository secret](https://docs.github.com/rest/codespaces/repository-secrets#create-or-update-a-repository-secret) |
| `create_or_update_secret_for_authenticated_user` | `PUT /user/codespaces/secrets/{secret_name}` | [Create or update a secret for the authenticated user](https://docs.github.com/rest/codespaces/secrets#create-or-update-a-secret-for-the-authenticated-user) |
| `create_with_pr_for_authenticated_user` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/codespaces` | [Create a codespace from a pull request](https://docs.github.com/rest/codespaces/codespaces#create-a-codespace-from-a-pull-request) |
| `create_with_repo_for_authenticated_user` | `POST /repos/{owner}/{repo}/codespaces` | [Create a codespace in a repository](https://docs.github.com/rest/codespaces/codespaces#create-a-codespace-in-a-repository) |
| `delete_codespaces_access_users` | `DELETE /orgs/{org}/codespaces/access/selected_users` | [Remove users from Codespaces access for an organization *(deprecated)*](https://docs.github.com/rest/codespaces/organizations#remove-users-from-codespaces-access-for-an-organization) |
| `delete_for_authenticated_user` | `DELETE /user/codespaces/{codespace_name}` | [Delete a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#delete-a-codespace-for-the-authenticated-user) |
| `delete_from_organization` | `DELETE /orgs/{org}/members/{username}/codespaces/{codespace_name}` | [Delete a codespace from the organization](https://docs.github.com/rest/codespaces/organizations#delete-a-codespace-from-the-organization) |
| `delete_org_secret` | `DELETE /orgs/{org}/codespaces/secrets/{secret_name}` | [Delete an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#delete-an-organization-secret) |
| `delete_repo_secret` | `DELETE /repos/{owner}/{repo}/codespaces/secrets/{secret_name}` | [Delete a repository secret](https://docs.github.com/rest/codespaces/repository-secrets#delete-a-repository-secret) |
| `delete_secret_for_authenticated_user` | `DELETE /user/codespaces/secrets/{secret_name}` | [Delete a secret for the authenticated user](https://docs.github.com/rest/codespaces/secrets#delete-a-secret-for-the-authenticated-user) |
| `export_for_authenticated_user` | `POST /user/codespaces/{codespace_name}/exports` | [Export a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#export-a-codespace-for-the-authenticated-user) |
| `get_codespaces_for_user_in_org` | `GET /orgs/{org}/members/{username}/codespaces` | [List codespaces for a user in organization](https://docs.github.com/rest/codespaces/organizations#list-codespaces-for-a-user-in-organization) |
| `get_export_details_for_authenticated_user` | `GET /user/codespaces/{codespace_name}/exports/{export_id}` | [Get details about a codespace export](https://docs.github.com/rest/codespaces/codespaces#get-details-about-a-codespace-export) |
| `get_for_authenticated_user` | `GET /user/codespaces/{codespace_name}` | [Get a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#get-a-codespace-for-the-authenticated-user) |
| `get_org_public_key` | `GET /orgs/{org}/codespaces/secrets/public-key` | [Get an organization public key](https://docs.github.com/rest/codespaces/organization-secrets#get-an-organization-public-key) |
| `get_org_secret` | `GET /orgs/{org}/codespaces/secrets/{secret_name}` | [Get an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#get-an-organization-secret) |
| `get_public_key_for_authenticated_user` | `GET /user/codespaces/secrets/public-key` | [Get public key for the authenticated user](https://docs.github.com/rest/codespaces/secrets#get-public-key-for-the-authenticated-user) |
| `get_repo_public_key` | `GET /repos/{owner}/{repo}/codespaces/secrets/public-key` | [Get a repository public key](https://docs.github.com/rest/codespaces/repository-secrets#get-a-repository-public-key) |
| `get_repo_secret` | `GET /repos/{owner}/{repo}/codespaces/secrets/{secret_name}` | [Get a repository secret](https://docs.github.com/rest/codespaces/repository-secrets#get-a-repository-secret) |
| `get_secret_for_authenticated_user` | `GET /user/codespaces/secrets/{secret_name}` | [Get a secret for the authenticated user](https://docs.github.com/rest/codespaces/secrets#get-a-secret-for-the-authenticated-user) |
| `list_devcontainers_in_repository_for_authenticated_user` | `GET /repos/{owner}/{repo}/codespaces/devcontainers` | [List devcontainer configurations in a repository for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#list-devcontainer-configurations-in-a-repository-for-the-authenticated-user) |
| `list_for_authenticated_user` | `GET /user/codespaces` | [List codespaces for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#list-codespaces-for-the-authenticated-user) |
| `list_in_organization` | `GET /orgs/{org}/codespaces` | [List codespaces for the organization](https://docs.github.com/rest/codespaces/organizations#list-codespaces-for-the-organization) |
| `list_in_repository_for_authenticated_user` | `GET /repos/{owner}/{repo}/codespaces` | [List codespaces in a repository for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#list-codespaces-in-a-repository-for-the-authenticated-user) |
| `list_org_secrets` | `GET /orgs/{org}/codespaces/secrets` | [List organization secrets](https://docs.github.com/rest/codespaces/organization-secrets#list-organization-secrets) |
| `list_repo_secrets` | `GET /repos/{owner}/{repo}/codespaces/secrets` | [List repository secrets](https://docs.github.com/rest/codespaces/repository-secrets#list-repository-secrets) |
| `list_repositories_for_secret_for_authenticated_user` | `GET /user/codespaces/secrets/{secret_name}/repositories` | [List selected repositories for a user secret](https://docs.github.com/rest/codespaces/secrets#list-selected-repositories-for-a-user-secret) |
| `list_secrets_for_authenticated_user` | `GET /user/codespaces/secrets` | [List secrets for the authenticated user](https://docs.github.com/rest/codespaces/secrets#list-secrets-for-the-authenticated-user) |
| `list_selected_repos_for_org_secret` | `GET /orgs/{org}/codespaces/secrets/{secret_name}/repositories` | [List selected repositories for an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#list-selected-repositories-for-an-organization-secret) |
| `pre_flight_with_repo_for_authenticated_user` | `GET /repos/{owner}/{repo}/codespaces/new` | [Get default attributes for a codespace](https://docs.github.com/rest/codespaces/codespaces#get-default-attributes-for-a-codespace) |
| `publish_for_authenticated_user` | `POST /user/codespaces/{codespace_name}/publish` | [Create a repository from an unpublished codespace](https://docs.github.com/rest/codespaces/codespaces#create-a-repository-from-an-unpublished-codespace) |
| `remove_repository_for_secret_for_authenticated_user` | `DELETE /user/codespaces/secrets/{secret_name}/repositories/{repository_id}` | [Remove a selected repository from a user secret](https://docs.github.com/rest/codespaces/secrets#remove-a-selected-repository-from-a-user-secret) |
| `remove_selected_repo_from_org_secret` | `DELETE /orgs/{org}/codespaces/secrets/{secret_name}/repositories/{repository_id}` | [Remove selected repository from an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#remove-selected-repository-from-an-organization-secret) |
| `repo_machines_for_authenticated_user` | `GET /repos/{owner}/{repo}/codespaces/machines` | [List available machine types for a repository](https://docs.github.com/rest/codespaces/machines#list-available-machine-types-for-a-repository) |
| `set_codespaces_access` | `PUT /orgs/{org}/codespaces/access` | [Manage access control for organization codespaces *(deprecated)*](https://docs.github.com/rest/codespaces/organizations#manage-access-control-for-organization-codespaces) |
| `set_codespaces_access_users` | `POST /orgs/{org}/codespaces/access/selected_users` | [Add users to Codespaces access for an organization *(deprecated)*](https://docs.github.com/rest/codespaces/organizations#add-users-to-codespaces-access-for-an-organization) |
| `set_repositories_for_secret_for_authenticated_user` | `PUT /user/codespaces/secrets/{secret_name}/repositories` | [Set selected repositories for a user secret](https://docs.github.com/rest/codespaces/secrets#set-selected-repositories-for-a-user-secret) |
| `set_selected_repos_for_org_secret` | `PUT /orgs/{org}/codespaces/secrets/{secret_name}/repositories` | [Set selected repositories for an organization secret](https://docs.github.com/rest/codespaces/organization-secrets#set-selected-repositories-for-an-organization-secret) |
| `start_for_authenticated_user` | `POST /user/codespaces/{codespace_name}/start` | [Start a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#start-a-codespace-for-the-authenticated-user) |
| `stop_for_authenticated_user` | `POST /user/codespaces/{codespace_name}/stop` | [Stop a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#stop-a-codespace-for-the-authenticated-user) |
| `stop_in_organization` | `POST /orgs/{org}/members/{username}/codespaces/{codespace_name}/stop` | [Stop a codespace for an organization user](https://docs.github.com/rest/codespaces/organizations#stop-a-codespace-for-an-organization-user) |
| `update_for_authenticated_user` | `PATCH /user/codespaces/{codespace_name}` | [Update a codespace for the authenticated user](https://docs.github.com/rest/codespaces/codespaces#update-a-codespace-for-the-authenticated-user) |

## copilot

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_copilot_seats_for_enterprise_teams` | `POST /enterprises/{enterprise}/copilot/billing/selected_enterprise_teams` | [Add enterprise teams to the Copilot subscription for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#add-enterprise-teams-to-the-copilot-subscription-for-an-enterprise) |
| `add_copilot_seats_for_enterprise_users` | `POST /enterprises/{enterprise}/copilot/billing/selected_users` | [Add users to the Copilot subscription for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#add-users-to-the-copilot-subscription-for-an-enterprise) |
| `add_copilot_seats_for_teams` | `POST /orgs/{org}/copilot/billing/selected_teams` | [Add teams to the Copilot subscription for an organization](https://docs.github.com/rest/copilot/copilot-user-management#add-teams-to-the-copilot-subscription-for-an-organization) |
| `add_copilot_seats_for_users` | `POST /orgs/{org}/copilot/billing/selected_users` | [Add users to the Copilot subscription for an organization](https://docs.github.com/rest/copilot/copilot-user-management#add-users-to-the-copilot-subscription-for-an-organization) |
| `add_organizations_to_enterprise_coding_agent_policy` | `POST /enterprises/{enterprise}/copilot/policies/coding_agent/organizations` | [Add organizations to the enterprise coding agent policy](https://docs.github.com/rest/copilot/copilot-coding-agent-management#add-organizations-to-the-enterprise-coding-agent-policy) |
| `cancel_copilot_seat_assignment_for_teams` | `DELETE /orgs/{org}/copilot/billing/selected_teams` | [Remove teams from the Copilot subscription for an organization](https://docs.github.com/rest/copilot/copilot-user-management#remove-teams-from-the-copilot-subscription-for-an-organization) |
| `cancel_copilot_seat_assignment_for_users` | `DELETE /orgs/{org}/copilot/billing/selected_users` | [Remove users from the Copilot subscription for an organization](https://docs.github.com/rest/copilot/copilot-user-management#remove-users-from-the-copilot-subscription-for-an-organization) |
| `cancel_copilot_seats_for_enterprise_teams` | `DELETE /enterprises/{enterprise}/copilot/billing/selected_enterprise_teams` | [Remove enterprise teams from the Copilot subscription for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#remove-enterprise-teams-from-the-copilot-subscription-for-an-enterprise) |
| `cancel_copilot_seats_for_enterprise_users` | `DELETE /enterprises/{enterprise}/copilot/billing/selected_users` | [Remove users from the Copilot subscription for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#remove-users-from-the-copilot-subscription-for-an-enterprise) |
| `copilot_content_exclusion_for_enterprise` | `GET /enterprises/{enterprise}/copilot/content_exclusion` | [Get Copilot content exclusion rules for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-content-exclusion-management#get-copilot-content-exclusion-rules-for-an-enterprise) |
| `copilot_content_exclusion_for_organization` | `GET /orgs/{org}/copilot/content_exclusion` | [Get Copilot content exclusion rules for an organization](https://docs.github.com/rest/copilot/copilot-content-exclusion-management#get-copilot-content-exclusion-rules-for-an-organization) |
| `copilot_enterprise_one_day_usage_metrics` | `GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-1-day` | [Get Copilot enterprise usage metrics for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-enterprise-usage-metrics-for-a-specific-day) |
| `copilot_enterprise_repos_one_day_report` | `GET /enterprises/{enterprise}/copilot/metrics/reports/repos-1-day` | [Get Copilot enterprise repository report for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-enterprise-repository-report-for-a-specific-day) |
| `copilot_enterprise_usage_metrics` | `GET /enterprises/{enterprise}/copilot/metrics/reports/enterprise-28-day/latest` | [Get Copilot enterprise usage metrics](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-enterprise-usage-metrics) |
| `copilot_enterprise_user_teams_one_day_report` | `GET /enterprises/{enterprise}/copilot/metrics/reports/user-teams-1-day` | [Get Copilot enterprise user-teams report for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-enterprise-user-teams-report-for-a-specific-day) |
| `copilot_organization_one_day_usage_metrics` | `GET /orgs/{org}/copilot/metrics/reports/organization-1-day` | [Get Copilot organization usage metrics for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-usage-metrics-for-a-specific-day) |
| `copilot_organization_repos_one_day_report` | `GET /orgs/{org}/copilot/metrics/reports/repos-1-day` | [Get Copilot organization repository report for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-repository-report-for-a-specific-day) |
| `copilot_organization_usage_metrics` | `GET /orgs/{org}/copilot/metrics/reports/organization-28-day/latest` | [Get Copilot organization usage metrics](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-usage-metrics) |
| `copilot_organization_user_teams_one_day_report` | `GET /orgs/{org}/copilot/metrics/reports/user-teams-1-day` | [Get Copilot organization user-teams report for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-user-teams-report-for-a-specific-day) |
| `copilot_organization_users_one_day_usage_metrics` | `GET /orgs/{org}/copilot/metrics/reports/users-1-day` | [Get Copilot organization users usage metrics for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-users-usage-metrics-for-a-specific-day) |
| `copilot_organization_users_usage_metrics` | `GET /orgs/{org}/copilot/metrics/reports/users-28-day/latest` | [Get Copilot organization users usage metrics](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-organization-users-usage-metrics) |
| `copilot_users_one_day_usage_metrics` | `GET /enterprises/{enterprise}/copilot/metrics/reports/users-1-day` | [Get Copilot users usage metrics for a specific day](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-users-usage-metrics-for-a-specific-day) |
| `copilot_users_usage_metrics` | `GET /enterprises/{enterprise}/copilot/metrics/reports/users-28-day/latest` | [Get Copilot users usage metrics](https://docs.github.com/rest/copilot/copilot-usage-metrics#get-copilot-users-usage-metrics) |
| `delete_copilot_custom_agents_source_for_enterprise` | `DELETE /enterprises/{enterprise}/copilot/custom-agents/source` | [Delete the custom agents source for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-custom-agents#delete-the-custom-agents-source-for-an-enterprise) |
| `delete_copilot_team_customizations` | `DELETE /orgs/{org}/teams/{team_slug}/copilot/customizations` | [Delete Copilot customizations for a team](https://docs.github.com/rest/copilot/copilot-team-customizations#delete-copilot-customizations-for-a-team) |
| `disable_copilot_coding_agent_for_repository_in_organization` | `DELETE /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}` | [Disable a repository for Copilot cloud agent in an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#disable-a-repository-for-copilot-cloud-agent-in-an-organization) |
| `enable_copilot_coding_agent_for_repository_in_organization` | `PUT /orgs/{org}/copilot/coding-agent/permissions/repositories/{repository_id}` | [Enable a repository for Copilot cloud agent in an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#enable-a-repository-for-copilot-cloud-agent-in-an-organization) |
| `get_copilot_cloud_agent_configuration` | `GET /repos/{owner}/{repo}/copilot/cloud-agent/configuration` | [Get Copilot cloud agent configuration for a repository](https://docs.github.com/rest/copilot/copilot-cloud-agent-management#get-copilot-cloud-agent-configuration-for-a-repository) |
| `get_copilot_coding_agent_permissions_organization` | `GET /orgs/{org}/copilot/coding-agent/permissions` | [Get Copilot cloud agent permissions for an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#get-copilot-cloud-agent-permissions-for-an-organization) |
| `get_copilot_custom_agents_for_enterprise` | `GET /enterprises/{enterprise}/copilot/custom-agents` | [Get custom agents for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-custom-agents#get-custom-agents-for-an-enterprise) |
| `get_copilot_custom_agents_source_for_enterprise` | `GET /enterprises/{enterprise}/copilot/custom-agents/source` | [Get the source organization for custom agents in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-custom-agents#get-the-source-organization-for-custom-agents-in-an-enterprise) |
| `get_copilot_organization_details` | `GET /orgs/{org}/copilot/billing` | [Get Copilot seat information and settings for an organization](https://docs.github.com/rest/copilot/copilot-user-management#get-copilot-seat-information-and-settings-for-an-organization) |
| `get_copilot_seat_details_for_enterprise_user` | `GET /enterprises/{enterprise}/members/{username}/copilot` | [Get Copilot seat assignment details for an enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#get-copilot-seat-assignment-details-for-an-enterprise-user) |
| `get_copilot_seat_details_for_user` | `GET /orgs/{org}/members/{username}/copilot` | [Get Copilot seat assignment details for a user](https://docs.github.com/rest/copilot/copilot-user-management#get-copilot-seat-assignment-details-for-a-user) |
| `get_copilot_team_customizations` | `GET /orgs/{org}/teams/{team_slug}/copilot/customizations` | [Get Copilot customizations for a team](https://docs.github.com/rest/copilot/copilot-team-customizations#get-copilot-customizations-for-a-team) |
| `get_enterprise_code_review_policy` | `GET /enterprises/{enterprise}/copilot/policies/code-review` | [Get the Copilot code review policy for an enterprise](https://docs.github.com/rest/copilot/copilot-code-review#get-the-copilot-code-review-policy-for-an-enterprise) |
| `get_organization_code_review_policy` | `GET /orgs/{org}/copilot/policies/code-review` | [Get the Copilot code review policy for an organization](https://docs.github.com/rest/copilot/copilot-code-review#get-the-copilot-code-review-policy-for-an-organization) |
| `get_organization_code_review_runner` | `GET /orgs/{org}/copilot/code-review/runner` | [Get the Copilot code review runner configuration for an organization](https://docs.github.com/rest/copilot/copilot-code-review#get-the-copilot-code-review-runner-configuration-for-an-organization) |
| `get_organization_code_review_settings` | `GET /orgs/{org}/copilot/code-review/settings` | [Get Copilot code review settings for an organization](https://docs.github.com/rest/copilot/copilot-code-review#get-copilot-code-review-settings-for-an-organization) |
| `get_organization_feature_policies` | `GET /orgs/{org}/copilot/feature-policies` | [Get feature policies for an organization](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-feature-policy-management#get-feature-policies-for-an-organization) |
| `get_organization_model_policies` | `GET /orgs/{org}/copilot/model-policies` | [Get model policies for an organization](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-model-policy-management#get-model-policies-for-an-organization) |
| `get_repository_code_review_settings` | `GET /repos/{owner}/{repo}/copilot/code-review/settings` | [Get Copilot code review settings for a repository](https://docs.github.com/rest/copilot/copilot-code-review#get-copilot-code-review-settings-for-a-repository) |
| `get_usage_records` | `GET /enterprises/{enterprise}/copilot/usage-records` | [Get Copilot usage records for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-usage-metrics#get-copilot-usage-records-for-an-enterprise) |
| `list_copilot_coding_agent_selected_repositories_for_organization` | `GET /orgs/{org}/copilot/coding-agent/permissions/repositories` | [List repositories enabled for Copilot cloud agent in an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#list-repositories-enabled-for-copilot-cloud-agent-in-an-organization) |
| `list_copilot_seats` | `GET /orgs/{org}/copilot/billing/seats` | [List all Copilot seat assignments for an organization](https://docs.github.com/rest/copilot/copilot-user-management#list-all-copilot-seat-assignments-for-an-organization) |
| `list_copilot_seats_for_enterprise` | `GET /enterprises/{enterprise}/copilot/billing/seats` | [List all Copilot seat assignments for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-user-management#list-all-copilot-seat-assignments-for-an-enterprise) |
| `remove_organizations_from_enterprise_coding_agent_policy` | `DELETE /enterprises/{enterprise}/copilot/policies/coding_agent/organizations` | [Remove organizations from the enterprise coding agent policy](https://docs.github.com/rest/copilot/copilot-coding-agent-management#remove-organizations-from-the-enterprise-coding-agent-policy) |
| `set_copilot_coding_agent_permissions_organization` | `PUT /orgs/{org}/copilot/coding-agent/permissions` | [Set Copilot cloud agent permissions for an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#set-copilot-cloud-agent-permissions-for-an-organization) |
| `set_copilot_coding_agent_selected_repositories_for_organization` | `PUT /orgs/{org}/copilot/coding-agent/permissions/repositories` | [Set selected repositories for Copilot cloud agent in an organization](https://docs.github.com/rest/copilot/copilot-coding-agent-management#set-selected-repositories-for-copilot-cloud-agent-in-an-organization) |
| `set_copilot_content_exclusion_for_enterprise` | `PUT /enterprises/{enterprise}/copilot/content_exclusion` | [Set Copilot content exclusion rules for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-content-exclusion-management#set-copilot-content-exclusion-rules-for-an-enterprise) |
| `set_copilot_content_exclusion_for_organization` | `PUT /orgs/{org}/copilot/content_exclusion` | [Set Copilot content exclusion rules for an organization](https://docs.github.com/rest/copilot/copilot-content-exclusion-management#set-copilot-content-exclusion-rules-for-an-organization) |
| `set_copilot_custom_agents_source_for_enterprise` | `PUT /enterprises/{enterprise}/copilot/custom-agents/source` | [Set the source organization for custom agents in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-custom-agents#set-the-source-organization-for-custom-agents-in-an-enterprise) |
| `set_copilot_team_customizations` | `PUT /orgs/{org}/teams/{team_slug}/copilot/customizations` | [Set Copilot customizations for a team](https://docs.github.com/rest/copilot/copilot-team-customizations#set-copilot-customizations-for-a-team) |
| `set_enterprise_code_review_policy` | `PUT /enterprises/{enterprise}/copilot/policies/code-review` | [Set the Copilot code review policy for an enterprise](https://docs.github.com/rest/copilot/copilot-code-review#set-the-copilot-code-review-policy-for-an-enterprise) |
| `set_enterprise_coding_agent_policy` | `PUT /enterprises/{enterprise}/copilot/policies/coding_agent` | [Set the coding agent policy for an enterprise](https://docs.github.com/rest/copilot/copilot-coding-agent-management#set-the-coding-agent-policy-for-an-enterprise) |
| `set_organization_code_review_policy` | `PUT /orgs/{org}/copilot/policies/code-review` | [Set the Copilot code review policy for an organization](https://docs.github.com/rest/copilot/copilot-code-review#set-the-copilot-code-review-policy-for-an-organization) |
| `set_organization_code_review_runner` | `PUT /orgs/{org}/copilot/code-review/runner` | [Set the Copilot code review runner configuration for an organization](https://docs.github.com/rest/copilot/copilot-code-review#set-the-copilot-code-review-runner-configuration-for-an-organization) |
| `update_organization_code_review_settings` | `PATCH /orgs/{org}/copilot/code-review/settings` | [Update Copilot code review settings for an organization](https://docs.github.com/rest/copilot/copilot-code-review#update-copilot-code-review-settings-for-an-organization) |
| `update_organization_feature_policies` | `PATCH /orgs/{org}/copilot/feature-policies` | [Update feature policies for an organization](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-feature-policy-management#update-feature-policies-for-an-organization) |
| `update_organization_model_policies` | `PATCH /orgs/{org}/copilot/model-policies` | [Update model policies for an organization](https://docs.github.com/enterprise-cloud@latest/rest/copilot/copilot-model-policy-management#update-model-policies-for-an-organization) |
| `update_repository_code_review_settings` | `PATCH /repos/{owner}/{repo}/copilot/code-review/settings` | [Update Copilot code review settings for a repository](https://docs.github.com/rest/copilot/copilot-code-review#update-copilot-code-review-settings-for-a-repository) |

## copilot_spaces

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_collaborator_for_org` | `POST /orgs/{org}/copilot-spaces/{space_number}/collaborators` | [Add a collaborator to an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/collaborators#add-a-collaborator-to-an-organization-copilot-space) |
| `add_collaborator_for_user` | `POST /users/{username}/copilot-spaces/{space_number}/collaborators` | [Add a collaborator to a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/collaborators#add-a-collaborator-to-a-copilot-space-for-a-user) |
| `create_for_org` | `POST /orgs/{org}/copilot-spaces` | [Create an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/copilot-spaces#create-an-organization-copilot-space) |
| `create_for_user` | `POST /users/{username}/copilot-spaces` | [Create a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/copilot-spaces#create-a-copilot-space-for-a-user) |
| `create_resource_for_org` | `POST /orgs/{org}/copilot-spaces/{space_number}/resources` | [Create a resource for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/resources#create-a-resource-for-an-organization-copilot-space) |
| `create_resource_for_user` | `POST /users/{username}/copilot-spaces/{space_number}/resources` | [Create a resource for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/resources#create-a-resource-for-a-copilot-space-for-a-user) |
| `delete_for_org` | `DELETE /orgs/{org}/copilot-spaces/{space_number}` | [Delete an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/copilot-spaces#delete-an-organization-copilot-space) |
| `delete_for_user` | `DELETE /users/{username}/copilot-spaces/{space_number}` | [Delete a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/copilot-spaces#delete-a-copilot-space-for-a-user) |
| `delete_resource_for_org` | `DELETE /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Delete a resource from an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/resources#delete-a-resource-from-an-organization-copilot-space) |
| `delete_resource_for_user` | `DELETE /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Delete a resource from a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/resources#delete-a-resource-from-a-copilot-space-for-a-user) |
| `get_for_org` | `GET /orgs/{org}/copilot-spaces/{space_number}` | [Get an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/copilot-spaces#get-an-organization-copilot-space) |
| `get_for_user` | `GET /users/{username}/copilot-spaces/{space_number}` | [Get a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/copilot-spaces#get-a-copilot-space-for-a-user) |
| `get_resource_for_org` | `GET /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Get a resource for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/resources#get-a-resource-for-an-organization-copilot-space) |
| `get_resource_for_user` | `GET /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Get a resource for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/resources#get-a-resource-for-a-copilot-space-for-a-user) |
| `list_collaborators_for_org` | `GET /orgs/{org}/copilot-spaces/{space_number}/collaborators` | [List collaborators for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/collaborators#list-collaborators-for-an-organization-copilot-space) |
| `list_collaborators_for_user` | `GET /users/{username}/copilot-spaces/{space_number}/collaborators` | [List collaborators for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/collaborators#list-collaborators-for-a-copilot-space-for-a-user) |
| `list_for_org` | `GET /orgs/{org}/copilot-spaces` | [List organization Copilot Spaces](https://docs.github.com/rest/copilot-spaces/copilot-spaces#list-organization-copilot-spaces) |
| `list_for_user` | `GET /users/{username}/copilot-spaces` | [List Copilot Spaces for a user](https://docs.github.com/rest/copilot-spaces/copilot-spaces#list-copilot-spaces-for-a-user) |
| `list_resources_for_org` | `GET /orgs/{org}/copilot-spaces/{space_number}/resources` | [List resources for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/resources#list-resources-for-an-organization-copilot-space) |
| `list_resources_for_user` | `GET /users/{username}/copilot-spaces/{space_number}/resources` | [List resources for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/resources#list-resources-for-a-copilot-space-for-a-user) |
| `remove_collaborator_for_org` | `DELETE /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}` | [Remove a collaborator from an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/collaborators#remove-a-collaborator-from-an-organization-copilot-space) |
| `remove_collaborator_for_user` | `DELETE /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}` | [Remove a collaborator from a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/collaborators#remove-a-collaborator-from-a-copilot-space-for-a-user) |
| `update_collaborator_for_org` | `PUT /orgs/{org}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}` | [Set a collaborator role for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/collaborators#set-a-collaborator-role-for-an-organization-copilot-space) |
| `update_collaborator_for_user` | `PUT /users/{username}/copilot-spaces/{space_number}/collaborators/{actor_type}/{actor_identifier}` | [Set a collaborator role for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/collaborators#set-a-collaborator-role-for-a-copilot-space-for-a-user) |
| `update_for_org` | `PUT /orgs/{org}/copilot-spaces/{space_number}` | [Set an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/copilot-spaces#set-an-organization-copilot-space) |
| `update_for_user` | `PUT /users/{username}/copilot-spaces/{space_number}` | [Set a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/copilot-spaces#set-a-copilot-space-for-a-user) |
| `update_resource_for_org` | `PUT /orgs/{org}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Set a resource for an organization Copilot Space](https://docs.github.com/rest/copilot-spaces/resources#set-a-resource-for-an-organization-copilot-space) |
| `update_resource_for_user` | `PUT /users/{username}/copilot-spaces/{space_number}/resources/{space_resource_id}` | [Set a resource for a Copilot Space for a user](https://docs.github.com/rest/copilot-spaces/resources#set-a-resource-for-a-copilot-space-for-a-user) |

## credentials

| Method | HTTP | Summary |
| --- | --- | --- |
| `revoke` | `POST /credentials/revoke` | [Revoke a list of credentials](https://docs.github.com/rest/credentials/revoke#revoke-a-list-of-credentials) |

## dependabot

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_selected_repo_to_org_secret` | `PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}` | [Add selected repository to an organization secret](https://docs.github.com/rest/dependabot/secrets#add-selected-repository-to-an-organization-secret) |
| `cancel_dismissal_request_for_repo` | `DELETE /repos/{owner}/{repo}/dismissal-requests/dependabot/{alert_number}` | [Cancel a dismissal request for a Dependabot alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#cancel-a-dismissal-request-for-a-dependabot-alert-for-a-repository) |
| `create_dismissal_request_for_repo` | `POST /repos/{owner}/{repo}/dismissal-requests/dependabot/{alert_number}` | [Create a dismissal request for a Dependabot alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#create-a-dismissal-request-for-a-dependabot-alert-for-a-repository) |
| `create_or_update_org_secret` | `PUT /orgs/{org}/dependabot/secrets/{secret_name}` | [Create or update an organization secret](https://docs.github.com/rest/dependabot/secrets#create-or-update-an-organization-secret) |
| `create_or_update_repo_secret` | `PUT /repos/{owner}/{repo}/dependabot/secrets/{secret_name}` | [Create or update a repository secret](https://docs.github.com/rest/dependabot/secrets#create-or-update-a-repository-secret) |
| `delete_org_secret` | `DELETE /orgs/{org}/dependabot/secrets/{secret_name}` | [Delete an organization secret](https://docs.github.com/rest/dependabot/secrets#delete-an-organization-secret) |
| `delete_repo_secret` | `DELETE /repos/{owner}/{repo}/dependabot/secrets/{secret_name}` | [Delete a repository secret](https://docs.github.com/rest/dependabot/secrets#delete-a-repository-secret) |
| `get_alert` | `GET /repos/{owner}/{repo}/dependabot/alerts/{alert_number}` | [Get a Dependabot alert](https://docs.github.com/rest/dependabot/alerts#get-a-dependabot-alert) |
| `get_dismissal_request_for_repo` | `GET /repos/{owner}/{repo}/dismissal-requests/dependabot/{alert_number}` | [Get a dismissal request for a Dependabot alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#get-a-dismissal-request-for-a-dependabot-alert-for-a-repository) |
| `get_org_public_key` | `GET /orgs/{org}/dependabot/secrets/public-key` | [Get an organization public key](https://docs.github.com/rest/dependabot/secrets#get-an-organization-public-key) |
| `get_org_secret` | `GET /orgs/{org}/dependabot/secrets/{secret_name}` | [Get an organization secret](https://docs.github.com/rest/dependabot/secrets#get-an-organization-secret) |
| `get_repo_public_key` | `GET /repos/{owner}/{repo}/dependabot/secrets/public-key` | [Get a repository public key](https://docs.github.com/rest/dependabot/secrets#get-a-repository-public-key) |
| `get_repo_secret` | `GET /repos/{owner}/{repo}/dependabot/secrets/{secret_name}` | [Get a repository secret](https://docs.github.com/rest/dependabot/secrets#get-a-repository-secret) |
| `get_repository_runner_settings` | `GET /repos/{owner}/{repo}/dependabot/runner-settings` | [Get repository Dependabot runner settings](https://docs.github.com/rest/dependabot/runner-settings#get-repository-dependabot-runner-settings) |
| `list_alerts_for_enterprise` | `GET /enterprises/{enterprise}/dependabot/alerts` | [List Dependabot alerts for an enterprise](https://docs.github.com/rest/dependabot/alerts#list-dependabot-alerts-for-an-enterprise) |
| `list_alerts_for_org` | `GET /orgs/{org}/dependabot/alerts` | [List Dependabot alerts for an organization](https://docs.github.com/rest/dependabot/alerts#list-dependabot-alerts-for-an-organization) |
| `list_alerts_for_repo` | `GET /repos/{owner}/{repo}/dependabot/alerts` | [List Dependabot alerts for a repository](https://docs.github.com/rest/dependabot/alerts#list-dependabot-alerts-for-a-repository) |
| `list_dismissal_requests_for_org` | `GET /orgs/{org}/dismissal-requests/dependabot` | [List dismissal requests for Dependabot alerts for an organization](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#list-dismissal-requests-for-dependabot-alerts-for-an-organization) |
| `list_dismissal_requests_for_repo` | `GET /repos/{owner}/{repo}/dismissal-requests/dependabot` | [List dismissal requests for Dependabot alerts for a repository](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#list-dismissal-requests-for-dependabot-alerts-for-a-repository) |
| `list_org_secrets` | `GET /orgs/{org}/dependabot/secrets` | [List organization secrets](https://docs.github.com/rest/dependabot/secrets#list-organization-secrets) |
| `list_repo_secrets` | `GET /repos/{owner}/{repo}/dependabot/secrets` | [List repository secrets](https://docs.github.com/rest/dependabot/secrets#list-repository-secrets) |
| `list_selected_repos_for_org_secret` | `GET /orgs/{org}/dependabot/secrets/{secret_name}/repositories` | [List selected repositories for an organization secret](https://docs.github.com/rest/dependabot/secrets#list-selected-repositories-for-an-organization-secret) |
| `remove_selected_repo_from_org_secret` | `DELETE /orgs/{org}/dependabot/secrets/{secret_name}/repositories/{repository_id}` | [Remove selected repository from an organization secret](https://docs.github.com/rest/dependabot/secrets#remove-selected-repository-from-an-organization-secret) |
| `repository_access_for_enterprise` | `GET /enterprises/{enterprise}/dependabot/repository-access` | [Lists the repositories Dependabot can access in an enterprise](https://docs.github.com/rest/dependabot/repository-access#lists-the-repositories-dependabot-can-access-in-an-enterprise) |
| `repository_access_for_org` | `GET /orgs/{org}/dependabot/repository-access` | [Lists the repositories Dependabot can access in an organization](https://docs.github.com/rest/dependabot/repository-access#lists-the-repositories-dependabot-can-access-in-an-organization) |
| `review_dismissal_request_for_repo` | `PATCH /repos/{owner}/{repo}/dismissal-requests/dependabot/{alert_number}` | [Review a dismissal request for a Dependabot alert for a repository](https://docs.github.com/enterprise-cloud@latest/rest/dependabot/alert-dismissal-requests#review-a-dismissal-request-for-a-dependabot-alert-for-a-repository) |
| `set_repository_access_default_level` | `PUT /orgs/{org}/dependabot/repository-access/default-level` | [Set the default repository access level for Dependabot](https://docs.github.com/rest/dependabot/repository-access#set-the-default-repository-access-level-for-dependabot) |
| `set_repository_access_default_level_for_enterprise` | `PUT /enterprises/{enterprise}/dependabot/repository-access/default-level` | [Set the default repository access level for Dependabot in an enterprise](https://docs.github.com/rest/dependabot/repository-access#set-the-default-repository-access-level-for-dependabot-in-an-enterprise) |
| `set_repository_runner_settings` | `PUT /repos/{owner}/{repo}/dependabot/runner-settings` | [Set repository Dependabot runner settings](https://docs.github.com/rest/dependabot/runner-settings#set-repository-dependabot-runner-settings) |
| `set_selected_repos_for_org_secret` | `PUT /orgs/{org}/dependabot/secrets/{secret_name}/repositories` | [Set selected repositories for an organization secret](https://docs.github.com/rest/dependabot/secrets#set-selected-repositories-for-an-organization-secret) |
| `update_alert` | `PATCH /repos/{owner}/{repo}/dependabot/alerts/{alert_number}` | [Update a Dependabot alert](https://docs.github.com/rest/dependabot/alerts#update-a-dependabot-alert) |
| `update_repository_access_for_enterprise` | `PATCH /enterprises/{enterprise}/dependabot/repository-access` | [Updates Dependabot's repository access list for an enterprise](https://docs.github.com/rest/dependabot/repository-access#updates-dependabots-repository-access-list-for-an-enterprise) |
| `update_repository_access_for_org` | `PATCH /orgs/{org}/dependabot/repository-access` | [Updates Dependabot's repository access list for an organization](https://docs.github.com/rest/dependabot/repository-access#updates-dependabots-repository-access-list-for-an-organization) |

## dependency_graph

| Method | HTTP | Summary |
| --- | --- | --- |
| `check_license_compliance_for_packages` | `POST /repos/{owner}/{repo}/license-compliance/package-checks` | [Check license compliance for packages](https://docs.github.com/enterprise-cloud@latest/rest/dependency-graph/license-compliance#check-license-compliance-for-packages) |
| `create_repository_snapshot` | `POST /repos/{owner}/{repo}/dependency-graph/snapshots` | [Create a snapshot of dependencies for a repository](https://docs.github.com/rest/dependency-graph/dependency-submission#create-a-snapshot-of-dependencies-for-a-repository) |
| `diff_range` | `GET /repos/{owner}/{repo}/dependency-graph/compare/{basehead}` | [Get a diff of the dependencies between commits](https://docs.github.com/rest/dependency-graph/dependency-review#get-a-diff-of-the-dependencies-between-commits) |
| `export_sbom` | `GET /repos/{owner}/{repo}/dependency-graph/sbom` | [Export a software bill of materials (SBOM) for a repository. *(deprecated)*](https://docs.github.com/rest/dependency-graph/sboms#export-a-software-bill-of-materials-sbom-for-a-repository) |
| `fetch_sbom_report` | `GET /repos/{owner}/{repo}/dependency-graph/sbom/fetch-report/{sbom_uuid}` | [Fetch a software bill of materials (SBOM) for a repository.](https://docs.github.com/rest/dependency-graph/sboms#fetch-a-software-bill-of-materials-sbom-for-a-repository) |
| `generate_sbom_report` | `GET /repos/{owner}/{repo}/dependency-graph/sbom/generate-report` | [Request generation of a software bill of materials (SBOM) for a repository.](https://docs.github.com/rest/dependency-graph/sboms#request-generation-of-a-software-bill-of-materials-sbom-for-a-repository) |
| `get_enterprise_license_policy` | `GET /enterprises/{enterprise}/license-compliance/policies/{policy_id}` | [Get the license compliance policy for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/dependency-graph/license-compliance#get-the-license-compliance-policy-for-an-enterprise) |
| `set_enterprise_license_policy` | `PUT /enterprises/{enterprise}/license-compliance/policies/{policy_id}` | [Set the license compliance policy for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/dependency-graph/license-compliance#set-the-license-compliance-policy-for-an-enterprise) |

## emojis

| Method | HTTP | Summary |
| --- | --- | --- |
| `get` | `GET /emojis` | [Get emojis](https://docs.github.com/rest/emojis/emojis#get-emojis) |

## enterprise_admin

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_custom_labels_to_self_hosted_runner_for_enterprise` | `POST /enterprises/{enterprise}/actions/runners/{runner_id}/labels` | [Add custom labels to a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#add-custom-labels-to-a-self-hosted-runner-for-an-enterprise) |
| `add_org_access_to_self_hosted_runner_group_in_enterprise` | `PUT /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/organizations/{org_id}` | [Add organization access to a self-hosted runner group in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#add-organization-access-to-a-self-hosted-runner-group-in-an-enterprise) |
| `add_self_hosted_runner_to_group_for_enterprise` | `PUT /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/runners/{runner_id}` | [Add a self-hosted runner to a group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#add-a-self-hosted-runner-to-a-group-for-an-enterprise) |
| `assign_enterprise_role_to_user` | `PUT /enterprises/{enterprise}/enterprise-roles/users/{username}/{role_id}` | [Assign an enterprise role to an enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#assign-an-enterprise-role-to-an-enterprise-user) |
| `assign_team_to_enterprise_role` | `PUT /enterprises/{enterprise}/enterprise-roles/teams/{team_slug}/{role_id}` | [Assign an enterprise role to a team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#assign-an-enterprise-role-to-a-team) |
| `create_audit_log_stream` | `POST /enterprises/{enterprise}/audit-log/streams` | [Create an audit log streaming configuration for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#create-an-audit-log-streaming-configuration-for-an-enterprise) |
| `create_enterprise_token_inventory_export` | `POST /enterprises/{enterprise}/credentials/exports` | [Create an enterprise token inventory export](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/token-inventory#create-an-enterprise-token-inventory-export) |
| `create_registration_token_for_enterprise` | `POST /enterprises/{enterprise}/actions/runners/registration-token` | [Create a registration token for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#create-a-registration-token-for-an-enterprise) |
| `create_remove_token_for_enterprise` | `POST /enterprises/{enterprise}/actions/runners/remove-token` | [Create a remove token for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#create-a-remove-token-for-an-enterprise) |
| `create_self_hosted_runner_group_for_enterprise` | `POST /enterprises/{enterprise}/actions/runner-groups` | [Create a self-hosted runner group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#create-a-self-hosted-runner-group-for-an-enterprise) |
| `custom_properties_for_orgs_create_or_update_enterprise_definition` | `PUT /enterprises/{enterprise}/org-properties/schema/{custom_property_name}` | [Create or update an organization custom property definition on an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#create-or-update-an-organization-custom-property-definition-on-an-enterprise) |
| `custom_properties_for_orgs_create_or_update_enterprise_definitions` | `PATCH /enterprises/{enterprise}/org-properties/schema` | [Create or update organization custom property definitions on an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#create-or-update-organization-custom-property-definitions-on-an-enterprise) |
| `custom_properties_for_orgs_create_or_update_enterprise_values` | `PATCH /enterprises/{enterprise}/org-properties/values` | [Create or update custom property values for organizations in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#create-or-update-custom-property-values-for-organizations-in-an-enterprise) |
| `custom_properties_for_orgs_delete_enterprise_definition` | `DELETE /enterprises/{enterprise}/org-properties/schema/{custom_property_name}` | [Remove an organization custom property definition from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#remove-an-organization-custom-property-definition-from-an-enterprise) |
| `custom_properties_for_orgs_get_enterprise_definition` | `GET /enterprises/{enterprise}/org-properties/schema/{custom_property_name}` | [Get an organization custom property definition from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#get-an-organization-custom-property-definition-from-an-enterprise) |
| `custom_properties_for_orgs_get_enterprise_definitions` | `GET /enterprises/{enterprise}/org-properties/schema` | [Get organization custom properties schema for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#get-organization-custom-properties-schema-for-an-enterprise) |
| `custom_properties_for_orgs_get_enterprise_values` | `GET /enterprises/{enterprise}/org-properties/values` | [List custom property values for organizations in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties-for-orgs#list-custom-property-values-for-organizations-in-an-enterprise) |
| `custom_properties_for_repos_create_or_update_enterprise_definition` | `PUT /enterprises/{enterprise}/properties/schema/{custom_property_name}` | [Create or update a custom property for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#create-or-update-a-custom-property-for-an-enterprise) |
| `custom_properties_for_repos_create_or_update_enterprise_definitions` | `PATCH /enterprises/{enterprise}/properties/schema` | [Create or update custom properties for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#create-or-update-custom-properties-for-an-enterprise) |
| `custom_properties_for_repos_delete_enterprise_definition` | `DELETE /enterprises/{enterprise}/properties/schema/{custom_property_name}` | [Remove a custom property for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#remove-a-custom-property-for-an-enterprise) |
| `custom_properties_for_repos_get_enterprise_definition` | `GET /enterprises/{enterprise}/properties/schema/{custom_property_name}` | [Get a custom property for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#get-a-custom-property-for-an-enterprise) |
| `custom_properties_for_repos_get_enterprise_definitions` | `GET /enterprises/{enterprise}/properties/schema` | [Get custom properties for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#get-custom-properties-for-an-enterprise) |
| `custom_properties_for_repos_promote_definition_to_enterprise` | `PUT /enterprises/{enterprise}/properties/schema/organizations/{org}/{custom_property_name}/promote` | [Promote a custom property to an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/custom-properties#promote-a-custom-property-to-an-enterprise) |
| `delete_audit_log_stream` | `DELETE /enterprises/{enterprise}/audit-log/streams/{stream_id}` | [Delete an audit log streaming configuration for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#delete-an-audit-log-streaming-configuration-for-an-enterprise) |
| `delete_scim_group_from_enterprise` | `DELETE /scim/v2/enterprises/{enterprise}/Groups/{scim_group_id}` | [Delete a SCIM group from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#delete-a-scim-group-from-an-enterprise) |
| `delete_self_hosted_runner_from_enterprise` | `DELETE /enterprises/{enterprise}/actions/runners/{runner_id}` | [Delete a self-hosted runner from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#delete-a-self-hosted-runner-from-an-enterprise) |
| `delete_self_hosted_runner_group_from_enterprise` | `DELETE /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}` | [Delete a self-hosted runner group from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#delete-a-self-hosted-runner-group-from-an-enterprise) |
| `delete_user_from_enterprise` | `DELETE /scim/v2/enterprises/{enterprise}/Users/{scim_user_id}` | [Delete a SCIM user from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#delete-a-scim-user-from-an-enterprise) |
| `delete_vss_manual_match` | `DELETE /enterprises/{enterprise}/visual-studio-subscriptions/{visual_studio_subscription_id}` | [Delete a Visual Studio subscription user match](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#delete-a-visual-studio-subscription-user-match) |
| `disable_access_restrictions` | `POST /enterprises/{enterprise}/access-restrictions/disable` | [Disable access restrictions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprises#disable-access-restrictions-for-an-enterprise) |
| `disable_selected_organization_github_actions_enterprise` | `DELETE /enterprises/{enterprise}/actions/permissions/organizations/{org_id}` | [Disable a selected organization for GitHub Actions in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#disable-a-selected-organization-for-github-actions-in-an-enterprise) |
| `enable_access_restrictions` | `POST /enterprises/{enterprise}/access-restrictions/enable` | [Enable access restrictions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprises#enable-access-restrictions-for-an-enterprise) |
| `enable_selected_organization_github_actions_enterprise` | `PUT /enterprises/{enterprise}/actions/permissions/organizations/{org_id}` | [Enable a selected organization for GitHub Actions in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#enable-a-selected-organization-for-github-actions-in-an-enterprise) |
| `get_allowed_actions_enterprise` | `GET /enterprises/{enterprise}/actions/permissions/selected-actions` | [Get allowed actions and reusable workflows for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-allowed-actions-and-reusable-workflows-for-an-enterprise) |
| `get_artifact_and_log_retention_settings` | `GET /enterprises/{enterprise}/actions/permissions/artifact-and-log-retention` | [Get artifact and log retention settings for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-artifact-and-log-retention-settings-for-an-enterprise) |
| `get_audit_log` | `GET /enterprises/{enterprise}/audit-log` | [Get the audit log for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#get-the-audit-log-for-an-enterprise) |
| `get_audit_log_stream_key` | `GET /enterprises/{enterprise}/audit-log/stream-key` | [Get the audit log stream key for encrypting secrets](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#get-the-audit-log-stream-key-for-encrypting-secrets) |
| `get_audit_log_streams` | `GET /enterprises/{enterprise}/audit-log/streams` | [List audit log stream configurations for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#list-audit-log-stream-configurations-for-an-enterprise) |
| `get_consumed_licenses` | `GET /enterprises/{enterprise}/consumed-licenses` | [List enterprise consumed licenses](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#list-enterprise-consumed-licenses) |
| `get_enterprise_apps_model_policies` | `GET /enterprises/{enterprise}/copilot/apps/model-policies` | [Get model policies for agent apps](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#get-model-policies-for-agent-apps) |
| `get_enterprise_feature_policies` | `GET /enterprises/{enterprise}/copilot/feature-policies` | [Get feature policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#get-feature-policies-for-an-enterprise) |
| `get_enterprise_fusion_model_policies` | `GET /enterprises/{enterprise}/copilot/fusion/model-policies` | [Get Copilot Fusion model policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#get-copilot-fusion-model-policies-for-an-enterprise) |
| `get_enterprise_innersource_vulnerability_sync_status` | `GET /enterprises/{enterprise}/innersource-vulnerabilities/sync/status/{job_id}` | [Get innersource vulnerability sync status for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/security-advisories#get-innersource-vulnerability-sync-status-for-an-enterprise) |
| `get_enterprise_model_policies` | `GET /enterprises/{enterprise}/copilot/model-policies` | [Get model policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#get-model-policies-for-an-enterprise) |
| `get_enterprise_role` | `GET /enterprises/{enterprise}/enterprise-roles/{role_id}` | [Get an enterprise role](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#get-an-enterprise-role) |
| `get_enterprise_ruleset_history` | `GET /enterprises/{enterprise}/rulesets/{ruleset_id}/history` | [Get enterprise ruleset history](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#get-enterprise-ruleset-history) |
| `get_enterprise_ruleset_version` | `GET /enterprises/{enterprise}/rulesets/{ruleset_id}/history/{version_id}` | [Get enterprise ruleset version](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#get-enterprise-ruleset-version) |
| `get_enterprise_team_model_policies` | `GET /enterprises/{enterprise}/teams/{team_id}/copilot/model-policies` | [Get model policies for an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#get-model-policies-for-an-enterprise-team) |
| `get_enterprise_token_inventory_export` | `GET /enterprises/{enterprise}/credentials/exports/{export_id}` | [Get an enterprise token inventory export](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/token-inventory#get-an-enterprise-token-inventory-export) |
| `get_enterprise_token_inventory_item` | `GET /enterprises/{enterprise}/credentials/{inventory_id}` | [Get an enterprise token inventory item *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/token-inventory#get-an-enterprise-token-inventory-item) |
| `get_fork_pr_contributor_approval_permissions` | `GET /enterprises/{enterprise}/actions/permissions/fork-pr-contributor-approval` | [Get fork PR contributor approval permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-fork-pr-contributor-approval-permissions-for-an-enterprise) |
| `get_github_actions_permissions_enterprise` | `GET /enterprises/{enterprise}/actions/permissions` | [Get GitHub Actions permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-github-actions-permissions-for-an-enterprise) |
| `get_license_sync_status` | `GET /enterprises/{enterprise}/license-sync-status` | [Get a license sync status](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#get-a-license-sync-status) |
| `get_one_audit_log_stream` | `GET /enterprises/{enterprise}/audit-log/streams/{stream_id}` | [List one audit log streaming configuration via a stream ID](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#list-one-audit-log-streaming-configuration-via-a-stream-id) |
| `get_private_repo_fork_pr_workflows_settings` | `GET /enterprises/{enterprise}/actions/permissions/fork-pr-workflows-private-repos` | [Get private repo fork PR workflow settings for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-private-repo-fork-pr-workflow-settings-for-an-enterprise) |
| `get_provisioning_information_for_enterprise_group` | `GET /scim/v2/enterprises/{enterprise}/Groups/{scim_group_id}` | [Get SCIM provisioning information for an enterprise group](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#get-scim-provisioning-information-for-an-enterprise-group) |
| `get_provisioning_information_for_enterprise_user` | `GET /scim/v2/enterprises/{enterprise}/Users/{scim_user_id}` | [Get SCIM provisioning information for an enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#get-scim-provisioning-information-for-an-enterprise-user) |
| `get_runner_version_deprecation_for_enterprise` | `GET /enterprises/{enterprise}/actions/runners/deprecations/{version}` | [Get runner version end-of-life schedule for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#get-runner-version-end-of-life-schedule-for-an-enterprise) |
| `get_self_hosted_runner_for_enterprise` | `GET /enterprises/{enterprise}/actions/runners/{runner_id}` | [Get a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#get-a-self-hosted-runner-for-an-enterprise) |
| `get_self_hosted_runner_group_for_enterprise` | `GET /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}` | [Get a self-hosted runner group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#get-a-self-hosted-runner-group-for-an-enterprise) |
| `get_self_hosted_runners_permissions` | `GET /enterprises/{enterprise}/actions/permissions/self-hosted-runners` | [Get self-hosted runners permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#get-self-hosted-runners-permissions-for-an-enterprise) |
| `get_server_statistics` | `GET /enterprise-installation/{enterprise_or_org}/server-statistics` | [Get GitHub Enterprise Server statistics](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/admin-stats#get-github-enterprise-server-statistics) |
| `grant_credential_authorizations` | `POST /enterprises/{enterprise}/credential-authorizations` | [Grant credential authorizations for enterprise organizations](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#grant-credential-authorizations-for-enterprise-organizations) |
| `list_enterprise_role_teams` | `GET /enterprises/{enterprise}/enterprise-roles/{role_id}/teams` | [List teams that are assigned to an enterprise role](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#list-teams-that-are-assigned-to-an-enterprise-role) |
| `list_enterprise_role_users` | `GET /enterprises/{enterprise}/enterprise-roles/{role_id}/users` | [List users that are assigned to an enterprise role](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#list-users-that-are-assigned-to-an-enterprise-role) |
| `list_enterprise_roles` | `GET /enterprises/{enterprise}/enterprise-roles` | [Get all enterprise roles for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#get-all-enterprise-roles-for-an-enterprise) |
| `list_enterprise_token_inventory` | `GET /enterprises/{enterprise}/credentials` | [List enterprise token inventory *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/token-inventory#list-enterprise-token-inventory) |
| `list_labels_for_self_hosted_runner_for_enterprise` | `GET /enterprises/{enterprise}/actions/runners/{runner_id}/labels` | [List labels for a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#list-labels-for-a-self-hosted-runner-for-an-enterprise) |
| `list_org_access_to_self_hosted_runner_group_in_enterprise` | `GET /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/organizations` | [List organization access to a self-hosted runner group in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#list-organization-access-to-a-self-hosted-runner-group-in-an-enterprise) |
| `list_provisioned_groups_enterprise` | `GET /scim/v2/enterprises/{enterprise}/Groups` | [List provisioned SCIM groups for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#list-provisioned-scim-groups-for-an-enterprise) |
| `list_provisioned_identities_enterprise` | `GET /scim/v2/enterprises/{enterprise}/Users` | [List SCIM provisioned identities for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#list-scim-provisioned-identities-for-an-enterprise) |
| `list_push_bypass_requests` | `GET /enterprises/{enterprise}/bypass-requests/push-rules` | [List push rule bypass requests within an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/bypass-requests#list-push-rule-bypass-requests-within-an-enterprise) |
| `list_runner_applications_for_enterprise` | `GET /enterprises/{enterprise}/actions/runners/downloads` | [List runner applications for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#list-runner-applications-for-an-enterprise) |
| `list_selected_organizations_enabled_github_actions_enterprise` | `GET /enterprises/{enterprise}/actions/permissions/organizations` | [List selected organizations enabled for GitHub Actions in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#list-selected-organizations-enabled-for-github-actions-in-an-enterprise) |
| `list_self_hosted_runner_groups_for_enterprise` | `GET /enterprises/{enterprise}/actions/runner-groups` | [List self-hosted runner groups for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#list-self-hosted-runner-groups-for-an-enterprise) |
| `list_self_hosted_runners_for_enterprise` | `GET /enterprises/{enterprise}/actions/runners` | [List self-hosted runners for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#list-self-hosted-runners-for-an-enterprise) |
| `list_self_hosted_runners_in_group_for_enterprise` | `GET /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/runners` | [List self-hosted runners in a group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#list-self-hosted-runners-in-a-group-for-an-enterprise) |
| `list_vss` | `GET /enterprises/{enterprise}/visual-studio-subscriptions` | [Get a list of Visual Studio subscriptions for the enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#get-a-list-of-visual-studio-subscriptions-for-the-enterprise) |
| `provision_enterprise_group` | `POST /scim/v2/enterprises/{enterprise}/Groups` | [Provision a SCIM enterprise group](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#provision-a-scim-enterprise-group) |
| `provision_enterprise_user` | `POST /scim/v2/enterprises/{enterprise}/Users` | [Provision a SCIM enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#provision-a-scim-enterprise-user) |
| `remove_all_custom_labels_from_self_hosted_runner_for_enterprise` | `DELETE /enterprises/{enterprise}/actions/runners/{runner_id}/labels` | [Remove all custom labels from a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#remove-all-custom-labels-from-a-self-hosted-runner-for-an-enterprise) |
| `remove_all_enterprise_roles_from_user` | `DELETE /enterprises/{enterprise}/enterprise-roles/users/{username}` | [Remove all enterprise roles from a user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#remove-all-enterprise-roles-from-a-user) |
| `remove_custom_label_from_self_hosted_runner_for_enterprise` | `DELETE /enterprises/{enterprise}/actions/runners/{runner_id}/labels/{name}` | [Remove a custom label from a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#remove-a-custom-label-from-a-self-hosted-runner-for-an-enterprise) |
| `remove_enterprise_user_role_assignment` | `DELETE /enterprises/{enterprise}/enterprise-roles/users/{username}/{role_id}` | [Remove enterprise user role assignment](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#remove-enterprise-user-role-assignment) |
| `remove_org_access_to_self_hosted_runner_group_in_enterprise` | `DELETE /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/organizations/{org_id}` | [Remove organization access to a self-hosted runner group in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#remove-organization-access-to-a-self-hosted-runner-group-in-an-enterprise) |
| `remove_self_hosted_runner_from_group_for_enterprise` | `DELETE /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/runners/{runner_id}` | [Remove a self-hosted runner from a group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#remove-a-self-hosted-runner-from-a-group-for-an-enterprise) |
| `revoke_all_credential_authorizations` | `POST /enterprises/{enterprise}/credential-authorizations/revoke-all` | [Revoke all credential authorizations for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#revoke-all-credential-authorizations-for-an-enterprise) |
| `revoke_all_enterprise_roles_team` | `DELETE /enterprises/{enterprise}/enterprise-roles/teams/{team_slug}` | [Remove all enterprise roles from a team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#remove-all-enterprise-roles-from-a-team) |
| `revoke_credential_authorizations_for_user` | `POST /enterprises/{enterprise}/credential-authorizations/{username}/revoke` | [Revoke credential authorizations for a user in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#revoke-credential-authorizations-for-a-user-in-an-enterprise) |
| `revoke_credential_type_for_enterprise` | `POST /enterprises/{enterprise}/credential-authorizations/revoke-credential-type` | [Revoke a single credential type for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#revoke-a-single-credential-type-for-an-enterprise) |
| `revoke_credential_type_for_user` | `POST /enterprises/{enterprise}/credential-authorizations/{username}/revoke-credential-type` | [Revoke a single credential type for a user in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#revoke-a-single-credential-type-for-a-user-in-an-enterprise) |
| `revoke_delegated_credential_authorizations` | `DELETE /enterprises/{enterprise}/credential-authorizations` | [Revoke enterprise-delegated credential authorizations](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/credential-authorizations#revoke-enterprise-delegated-credential-authorizations) |
| `revoke_enterprise_role_team` | `DELETE /enterprises/{enterprise}/enterprise-roles/teams/{team_slug}/{role_id}` | [Remove an enterprise role from a team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/enterprise-roles#remove-an-enterprise-role-from-a-team) |
| `set_allowed_actions_enterprise` | `PUT /enterprises/{enterprise}/actions/permissions/selected-actions` | [Set allowed actions and reusable workflows for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-allowed-actions-and-reusable-workflows-for-an-enterprise) |
| `set_artifact_and_log_retention_settings` | `PUT /enterprises/{enterprise}/actions/permissions/artifact-and-log-retention` | [Set artifact and log retention settings for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-artifact-and-log-retention-settings-for-an-enterprise) |
| `set_custom_labels_for_self_hosted_runner_for_enterprise` | `PUT /enterprises/{enterprise}/actions/runners/{runner_id}/labels` | [Set custom labels for a self-hosted runner for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runners#set-custom-labels-for-a-self-hosted-runner-for-an-enterprise) |
| `set_fork_pr_contributor_approval_permissions` | `PUT /enterprises/{enterprise}/actions/permissions/fork-pr-contributor-approval` | [Set fork PR contributor approval permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-fork-pr-contributor-approval-permissions-for-an-enterprise) |
| `set_github_actions_permissions_enterprise` | `PUT /enterprises/{enterprise}/actions/permissions` | [Set GitHub Actions permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-github-actions-permissions-for-an-enterprise) |
| `set_information_for_provisioned_enterprise_group` | `PUT /scim/v2/enterprises/{enterprise}/Groups/{scim_group_id}` | [Set SCIM information for a provisioned enterprise group](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#set-scim-information-for-a-provisioned-enterprise-group) |
| `set_information_for_provisioned_enterprise_user` | `PUT /scim/v2/enterprises/{enterprise}/Users/{scim_user_id}` | [Set SCIM information for a provisioned enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#set-scim-information-for-a-provisioned-enterprise-user) |
| `set_org_access_to_self_hosted_runner_group_in_enterprise` | `PUT /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/organizations` | [Set organization access for a self-hosted runner group in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#set-organization-access-for-a-self-hosted-runner-group-in-an-enterprise) |
| `set_private_repo_fork_pr_workflows_settings` | `PUT /enterprises/{enterprise}/actions/permissions/fork-pr-workflows-private-repos` | [Set private repo fork PR workflow settings for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-private-repo-fork-pr-workflow-settings-for-an-enterprise) |
| `set_selected_organizations_enabled_github_actions_enterprise` | `PUT /enterprises/{enterprise}/actions/permissions/organizations` | [Set selected organizations enabled for GitHub Actions in an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-selected-organizations-enabled-for-github-actions-in-an-enterprise) |
| `set_self_hosted_runners_in_group_for_enterprise` | `PUT /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}/runners` | [Set self-hosted runners in a group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#set-self-hosted-runners-in-a-group-for-an-enterprise) |
| `set_self_hosted_runners_permissions` | `PUT /enterprises/{enterprise}/actions/permissions/self-hosted-runners` | [Set self-hosted runners permissions for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/permissions#set-self-hosted-runners-permissions-for-an-enterprise) |
| `sync_enterprise_innersource_vulnerabilities` | `POST /enterprises/{enterprise}/innersource-vulnerabilities/sync` | [Sync innersource vulnerabilities for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/security-advisories#sync-innersource-vulnerabilities-for-an-enterprise) |
| `update_attribute_for_enterprise_group` | `PATCH /scim/v2/enterprises/{enterprise}/Groups/{scim_group_id}` | [Update an attribute for a SCIM enterprise group](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#update-an-attribute-for-a-scim-enterprise-group) |
| `update_attribute_for_enterprise_user` | `PATCH /scim/v2/enterprises/{enterprise}/Users/{scim_user_id}` | [Update an attribute for a SCIM enterprise user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/scim#update-an-attribute-for-a-scim-enterprise-user) |
| `update_audit_log_stream` | `PUT /enterprises/{enterprise}/audit-log/streams/{stream_id}` | [Update an existing audit log stream configuration](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/audit-log#update-an-existing-audit-log-stream-configuration) |
| `update_enterprise_apps_model_policies` | `PATCH /enterprises/{enterprise}/copilot/apps/model-policies` | [Update model policies for enterprise apps](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#update-model-policies-for-enterprise-apps) |
| `update_enterprise_feature_policies` | `PATCH /enterprises/{enterprise}/copilot/feature-policies` | [Update feature policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#update-feature-policies-for-an-enterprise) |
| `update_enterprise_fusion_model_policies` | `PATCH /enterprises/{enterprise}/copilot/fusion/model-policies` | [Update Copilot Fusion model policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#update-copilot-fusion-model-policies-for-an-enterprise) |
| `update_enterprise_model_policies` | `PATCH /enterprises/{enterprise}/copilot/model-policies` | [Update model policies for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#update-model-policies-for-an-enterprise) |
| `update_enterprise_team_model_policies` | `PATCH /enterprises/{enterprise}/teams/{team_id}/copilot/model-policies` | [Update model policies for an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/ai-controls#update-model-policies-for-an-enterprise-team) |
| `update_self_hosted_runner_group_for_enterprise` | `PATCH /enterprises/{enterprise}/actions/runner-groups/{runner_group_id}` | [Update a self-hosted runner group for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/actions/self-hosted-runner-groups#update-a-self-hosted-runner-group-for-an-enterprise) |
| `update_vss_manual_match` | `PUT /enterprises/{enterprise}/visual-studio-subscriptions/{visual_studio_subscription_id}` | [Add or update a Visual Studio subscription user match](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/licensing#add-or-update-a-visual-studio-subscription-user-match) |

## enterprise_apps

| Method | HTTP | Summary |
| --- | --- | --- |
| `change_installation_repository_access_selection` | `PATCH /enterprises/{enterprise}/apps/organizations/{org}/installations/{installation_id}/repositories` | [Toggle installation repository access between selected and all repositories](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#toggle-installation-repository-access-between-selected-and-all-repositories) |
| `create_installation` | `POST /enterprises/{enterprise}/apps/organizations/{org}/installations` | [Install a GitHub App on an enterprise-owned organization](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#install-a-github-app-on-an-enterprise-owned-organization) |
| `delete_installation` | `DELETE /enterprises/{enterprise}/apps/organizations/{org}/installations/{installation_id}` | [Uninstall a GitHub App from an enterprise-owned organization](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#uninstall-a-github-app-from-an-enterprise-owned-organization) |
| `grant_repository_access_to_installation` | `PATCH /enterprises/{enterprise}/apps/organizations/{org}/installations/{installation_id}/repositories/add` | [Grant repository access to an organization installation](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#grant-repository-access-to-an-organization-installation) |
| `installable_organization_accessible_repositories` | `GET /enterprises/{enterprise}/apps/installable_organizations/{org}/accessible_repositories` | [Get repositories belonging to an enterprise-owned organization](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#get-repositories-belonging-to-an-enterprise-owned-organization) |
| `installable_organizations` | `GET /enterprises/{enterprise}/apps/installable_organizations` | [Get enterprise-owned organizations that can have GitHub Apps installed](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#get-enterprise-owned-organizations-that-can-have-github-apps-installed) |
| `organization_installation_repositories` | `GET /enterprises/{enterprise}/apps/organizations/{org}/installations/{installation_id}/repositories` | [Get the repositories accessible to a given GitHub App installation](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#get-the-repositories-accessible-to-a-given-github-app-installation) |
| `organization_installations` | `GET /enterprises/{enterprise}/apps/organizations/{org}/installations` | [List GitHub Apps installed on an enterprise-owned organization](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#list-github-apps-installed-on-an-enterprise-owned-organization) |
| `remove_repository_access_to_installation` | `PATCH /enterprises/{enterprise}/apps/organizations/{org}/installations/{installation_id}/repositories/remove` | [Remove repository access from an organization installation](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/organization-installations#remove-repository-access-from-an-organization-installation) |

## enterprise_team_memberships

| Method | HTTP | Summary |
| --- | --- | --- |
| `add` | `PUT /enterprises/{enterprise}/teams/{enterprise-team}/memberships/{username}` | [Add team member](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#add-team-member) |
| `bulk_add` | `POST /enterprises/{enterprise}/teams/{enterprise-team}/memberships/add` | [Bulk add team members](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#bulk-add-team-members) |
| `bulk_remove` | `POST /enterprises/{enterprise}/teams/{enterprise-team}/memberships/remove` | [Bulk remove team members](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#bulk-remove-team-members) |
| `get` | `GET /enterprises/{enterprise}/teams/{enterprise-team}/memberships/{username}` | [Get enterprise team membership](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#get-enterprise-team-membership) |
| `list` | `GET /enterprises/{enterprise}/teams/{enterprise-team}/memberships` | [List members in an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#list-members-in-an-enterprise-team) |
| `list_teams_for_user` | `GET /enterprises/{enterprise}/members/{username}/teams` | [List enterprise teams for a user](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#list-enterprise-teams-for-a-user) |
| `remove` | `DELETE /enterprises/{enterprise}/teams/{enterprise-team}/memberships/{username}` | [Remove team membership](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-members#remove-team-membership) |

## enterprise_team_organizations

| Method | HTTP | Summary |
| --- | --- | --- |
| `add` | `PUT /enterprises/{enterprise}/teams/{enterprise-team}/organizations/{org}` | [Add an organization assignment](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#add-an-organization-assignment) |
| `bulk_add` | `POST /enterprises/{enterprise}/teams/{enterprise-team}/organizations/add` | [Add organization assignments](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#add-organization-assignments) |
| `bulk_remove` | `POST /enterprises/{enterprise}/teams/{enterprise-team}/organizations/remove` | [Remove organization assignments](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#remove-organization-assignments) |
| `delete` | `DELETE /enterprises/{enterprise}/teams/{enterprise-team}/organizations/{org}` | [Delete an organization assignment](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#delete-an-organization-assignment) |
| `get_assignment` | `GET /enterprises/{enterprise}/teams/{enterprise-team}/organizations/{org}` | [Get organization assignment](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#get-organization-assignment) |
| `get_assignments` | `GET /enterprises/{enterprise}/teams/{enterprise-team}/organizations` | [Get organization assignments](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-team-organizations#get-organization-assignments) |

## enterprise_teams

| Method | HTTP | Summary |
| --- | --- | --- |
| `create` | `POST /enterprises/{enterprise}/teams` | [Create an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-teams#create-an-enterprise-team) |
| `delete` | `DELETE /enterprises/{enterprise}/teams/{team_slug}` | [Delete an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-teams#delete-an-enterprise-team) |
| `get` | `GET /enterprises/{enterprise}/teams/{team_slug}` | [Get an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-teams#get-an-enterprise-team) |
| `list` | `GET /enterprises/{enterprise}/teams` | [List enterprise teams](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-teams#list-enterprise-teams) |
| `update` | `PATCH /enterprises/{enterprise}/teams/{team_slug}` | [Update an enterprise team](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-teams/enterprise-teams#update-an-enterprise-team) |

## gists

| Method | HTTP | Summary |
| --- | --- | --- |
| `check_is_starred` | `GET /gists/{gist_id}/star` | [Check if a gist is starred](https://docs.github.com/rest/gists/gists#check-if-a-gist-is-starred) |
| `create` | `POST /gists` | [Create a gist](https://docs.github.com/rest/gists/gists#create-a-gist) |
| `create_comment` | `POST /gists/{gist_id}/comments` | [Create a gist comment](https://docs.github.com/rest/gists/comments#create-a-gist-comment) |
| `delete` | `DELETE /gists/{gist_id}` | [Delete a gist](https://docs.github.com/rest/gists/gists#delete-a-gist) |
| `delete_comment` | `DELETE /gists/{gist_id}/comments/{comment_id}` | [Delete a gist comment](https://docs.github.com/rest/gists/comments#delete-a-gist-comment) |
| `fork` | `POST /gists/{gist_id}/forks` | [Fork a gist](https://docs.github.com/rest/gists/gists#fork-a-gist) |
| `get` | `GET /gists/{gist_id}` | [Get a gist](https://docs.github.com/rest/gists/gists#get-a-gist) |
| `get_comment` | `GET /gists/{gist_id}/comments/{comment_id}` | [Get a gist comment](https://docs.github.com/rest/gists/comments#get-a-gist-comment) |
| `get_revision` | `GET /gists/{gist_id}/{sha}` | [Get a gist revision](https://docs.github.com/rest/gists/gists#get-a-gist-revision) |
| `list` | `GET /gists` | [List gists for the authenticated user](https://docs.github.com/rest/gists/gists#list-gists-for-the-authenticated-user) |
| `list_comments` | `GET /gists/{gist_id}/comments` | [List gist comments](https://docs.github.com/rest/gists/comments#list-gist-comments) |
| `list_commits` | `GET /gists/{gist_id}/commits` | [List gist commits](https://docs.github.com/rest/gists/gists#list-gist-commits) |
| `list_for_user` | `GET /users/{username}/gists` | [List gists for a user](https://docs.github.com/rest/gists/gists#list-gists-for-a-user) |
| `list_forks` | `GET /gists/{gist_id}/forks` | [List gist forks](https://docs.github.com/rest/gists/gists#list-gist-forks) |
| `list_public` | `GET /gists/public` | [List public gists](https://docs.github.com/rest/gists/gists#list-public-gists) |
| `list_starred` | `GET /gists/starred` | [List starred gists](https://docs.github.com/rest/gists/gists#list-starred-gists) |
| `star` | `PUT /gists/{gist_id}/star` | [Star a gist](https://docs.github.com/rest/gists/gists#star-a-gist) |
| `unstar` | `DELETE /gists/{gist_id}/star` | [Unstar a gist](https://docs.github.com/rest/gists/gists#unstar-a-gist) |
| `update` | `PATCH /gists/{gist_id}` | [Update a gist](https://docs.github.com/rest/gists/gists#update-a-gist) |
| `update_comment` | `PATCH /gists/{gist_id}/comments/{comment_id}` | [Update a gist comment](https://docs.github.com/rest/gists/comments#update-a-gist-comment) |

## git

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_blob` | `POST /repos/{owner}/{repo}/git/blobs` | [Create a blob](https://docs.github.com/rest/git/blobs#create-a-blob) |
| `create_commit` | `POST /repos/{owner}/{repo}/git/commits` | [Create a commit](https://docs.github.com/rest/git/commits#create-a-commit) |
| `create_ref` | `POST /repos/{owner}/{repo}/git/refs` | [Create a reference](https://docs.github.com/rest/git/refs#create-a-reference) |
| `create_tag` | `POST /repos/{owner}/{repo}/git/tags` | [Create a tag object](https://docs.github.com/rest/git/tags#create-a-tag-object) |
| `create_tree` | `POST /repos/{owner}/{repo}/git/trees` | [Create a tree](https://docs.github.com/rest/git/trees#create-a-tree) |
| `delete_ref` | `DELETE /repos/{owner}/{repo}/git/refs/{ref}` | [Delete a reference](https://docs.github.com/rest/git/refs#delete-a-reference) |
| `get_blob` | `GET /repos/{owner}/{repo}/git/blobs/{file_sha}` | [Get a blob](https://docs.github.com/rest/git/blobs#get-a-blob) |
| `get_commit` | `GET /repos/{owner}/{repo}/git/commits/{commit_sha}` | [Get a commit object](https://docs.github.com/rest/git/commits#get-a-commit-object) |
| `get_ref` | `GET /repos/{owner}/{repo}/git/ref/{ref}` | [Get a reference](https://docs.github.com/rest/git/refs#get-a-reference) |
| `get_tag` | `GET /repos/{owner}/{repo}/git/tags/{tag_sha}` | [Get a tag](https://docs.github.com/rest/git/tags#get-a-tag) |
| `get_tree` | `GET /repos/{owner}/{repo}/git/trees/{tree_sha}` | [Get a tree](https://docs.github.com/rest/git/trees#get-a-tree) |
| `list_matching_refs` | `GET /repos/{owner}/{repo}/git/matching-refs/{ref}` | [List matching references](https://docs.github.com/rest/git/refs#list-matching-references) |
| `update_ref` | `PATCH /repos/{owner}/{repo}/git/refs/{ref}` | [Update a reference](https://docs.github.com/rest/git/refs#update-a-reference) |

## gitignore

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_all_templates` | `GET /gitignore/templates` | [Get all gitignore templates](https://docs.github.com/rest/gitignore/gitignore#get-all-gitignore-templates) |
| `get_template` | `GET /gitignore/templates/{name}` | [Get a gitignore template](https://docs.github.com/rest/gitignore/gitignore#get-a-gitignore-template) |

## hosted_compute

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_network_configuration_for_enterprise` | `POST /enterprises/{enterprise}/network-configurations` | [Create a hosted compute network configuration for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#create-a-hosted-compute-network-configuration-for-an-enterprise) |
| `create_network_configuration_for_org` | `POST /orgs/{org}/settings/network-configurations` | [Create a hosted compute network configuration for an organization](https://docs.github.com/rest/orgs/network-configurations#create-a-hosted-compute-network-configuration-for-an-organization) |
| `delete_network_configuration_from_enterprise` | `DELETE /enterprises/{enterprise}/network-configurations/{network_configuration_id}` | [Delete a hosted compute network configuration from an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#delete-a-hosted-compute-network-configuration-from-an-enterprise) |
| `delete_network_configuration_from_org` | `DELETE /orgs/{org}/settings/network-configurations/{network_configuration_id}` | [Delete a hosted compute network configuration from an organization](https://docs.github.com/rest/orgs/network-configurations#delete-a-hosted-compute-network-configuration-from-an-organization) |
| `get_network_configuration_for_enterprise` | `GET /enterprises/{enterprise}/network-configurations/{network_configuration_id}` | [Get a hosted compute network configuration for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#get-a-hosted-compute-network-configuration-for-an-enterprise) |
| `get_network_configuration_for_org` | `GET /orgs/{org}/settings/network-configurations/{network_configuration_id}` | [Get a hosted compute network configuration for an organization](https://docs.github.com/rest/orgs/network-configurations#get-a-hosted-compute-network-configuration-for-an-organization) |
| `get_network_settings_for_enterprise` | `GET /enterprises/{enterprise}/network-settings/{network_settings_id}` | [Get a hosted compute network settings resource for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#get-a-hosted-compute-network-settings-resource-for-an-enterprise) |
| `get_network_settings_for_org` | `GET /orgs/{org}/settings/network-settings/{network_settings_id}` | [Get a hosted compute network settings resource for an organization](https://docs.github.com/rest/orgs/network-configurations#get-a-hosted-compute-network-settings-resource-for-an-organization) |
| `list_network_configurations_for_enterprise` | `GET /enterprises/{enterprise}/network-configurations` | [List hosted compute network configurations for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#list-hosted-compute-network-configurations-for-an-enterprise) |
| `list_network_configurations_for_org` | `GET /orgs/{org}/settings/network-configurations` | [List hosted compute network configurations for an organization](https://docs.github.com/rest/orgs/network-configurations#list-hosted-compute-network-configurations-for-an-organization) |
| `update_network_configuration_for_enterprise` | `PATCH /enterprises/{enterprise}/network-configurations/{network_configuration_id}` | [Update a hosted compute network configuration for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/network-configurations#update-a-hosted-compute-network-configuration-for-an-enterprise) |
| `update_network_configuration_for_org` | `PATCH /orgs/{org}/settings/network-configurations/{network_configuration_id}` | [Update a hosted compute network configuration for an organization](https://docs.github.com/rest/orgs/network-configurations#update-a-hosted-compute-network-configuration-for-an-organization) |

## interactions

| Method | HTTP | Summary |
| --- | --- | --- |
| `get_pull_request_bypass_list_for_repo` | `GET /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list` | [Get pull request creation cap bypass list for a repository](https://docs.github.com/rest/interactions/repos#get-pull-request-creation-cap-bypass-list-for-a-repository) |
| `get_pull_request_creation_cap_for_org` | `GET /orgs/{org}/interaction-limits/pulls/creation-cap` | [Get pull request creation cap for an org](https://docs.github.com/rest/interactions/orgs#get-pull-request-creation-cap-for-an-org) |
| `get_pull_request_creation_cap_for_repo` | `GET /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap` | [Get pull request creation cap for a repository](https://docs.github.com/rest/interactions/repos#get-pull-request-creation-cap-for-a-repository) |
| `get_restrictions_for_authenticated_user` | `GET /user/interaction-limits` | [Get interaction restrictions for your public repositories](https://docs.github.com/rest/interactions/user#get-interaction-restrictions-for-your-public-repositories) |
| `get_restrictions_for_org` | `GET /orgs/{org}/interaction-limits` | [Get interaction restrictions for an organization](https://docs.github.com/rest/interactions/orgs#get-interaction-restrictions-for-an-organization) |
| `get_restrictions_for_repo` | `GET /repos/{owner}/{repo}/interaction-limits` | [Get interaction restrictions for a repository](https://docs.github.com/rest/interactions/repos#get-interaction-restrictions-for-a-repository) |
| `remove_pull_request_bypass_list_for_repo` | `DELETE /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list` | [Remove users from the pull request creation cap bypass list for a repository](https://docs.github.com/rest/interactions/repos#remove-users-from-the-pull-request-creation-cap-bypass-list-for-a-repository) |
| `remove_restrictions_for_authenticated_user` | `DELETE /user/interaction-limits` | [Remove interaction restrictions from your public repositories](https://docs.github.com/rest/interactions/user#remove-interaction-restrictions-from-your-public-repositories) |
| `remove_restrictions_for_org` | `DELETE /orgs/{org}/interaction-limits` | [Remove interaction restrictions for an organization](https://docs.github.com/rest/interactions/orgs#remove-interaction-restrictions-for-an-organization) |
| `remove_restrictions_for_repo` | `DELETE /repos/{owner}/{repo}/interaction-limits` | [Remove interaction restrictions for a repository](https://docs.github.com/rest/interactions/repos#remove-interaction-restrictions-for-a-repository) |
| `set_pull_request_bypass_list_for_repo` | `PUT /repos/{owner}/{repo}/interaction-limits/pulls/bypass-list` | [Add users to the pull request creation cap bypass list for a repository](https://docs.github.com/rest/interactions/repos#add-users-to-the-pull-request-creation-cap-bypass-list-for-a-repository) |
| `set_restrictions_for_authenticated_user` | `PUT /user/interaction-limits` | [Set interaction restrictions for your public repositories](https://docs.github.com/rest/interactions/user#set-interaction-restrictions-for-your-public-repositories) |
| `set_restrictions_for_org` | `PUT /orgs/{org}/interaction-limits` | [Set interaction restrictions for an organization](https://docs.github.com/rest/interactions/orgs#set-interaction-restrictions-for-an-organization) |
| `set_restrictions_for_repo` | `PUT /repos/{owner}/{repo}/interaction-limits` | [Set interaction restrictions for a repository](https://docs.github.com/rest/interactions/repos#set-interaction-restrictions-for-a-repository) |
| `update_pull_request_creation_cap_for_org` | `PATCH /orgs/{org}/interaction-limits/pulls/creation-cap` | [Update pull request creation cap for an org](https://docs.github.com/rest/interactions/orgs#update-pull-request-creation-cap-for-an-org) |
| `update_pull_request_creation_cap_for_repo` | `PATCH /repos/{owner}/{repo}/interaction-limits/pulls/creation-cap` | [Update pull request creation cap for a repository](https://docs.github.com/rest/interactions/repos#update-pull-request-creation-cap-for-a-repository) |

## issues

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_assignees` | `POST /repos/{owner}/{repo}/issues/{issue_number}/assignees` | [Add assignees to an issue](https://docs.github.com/rest/issues/assignees#add-assignees-to-an-issue) |
| `add_blocked_by_dependency` | `POST /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by` | [Add a dependency an issue is blocked by](https://docs.github.com/rest/issues/issue-dependencies#add-a-dependency-an-issue-is-blocked-by) |
| `add_issue_field_values` | `POST /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values` | [Add issue field values to an issue](https://docs.github.com/rest/issues/issue-field-values#add-issue-field-values-to-an-issue) |
| `add_labels` | `POST /repos/{owner}/{repo}/issues/{issue_number}/labels` | [Add labels to an issue](https://docs.github.com/rest/issues/labels#add-labels-to-an-issue) |
| `add_relates_to` | `POST /repos/{owner}/{repo}/issues/{issue_number}/relates_to` | [Add a related issue](https://docs.github.com/rest/issues/issues#add-a-related-issue) |
| `add_sub_issue` | `POST /repos/{owner}/{repo}/issues/{issue_number}/sub_issues` | [Add sub-issue](https://docs.github.com/rest/issues/sub-issues#add-sub-issue) |
| `approve_suggestion` | `POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/approve` | [Approve an issue suggestion](https://docs.github.com/rest/issues/issues#approve-an-issue-suggestion) |
| `check_user_can_be_assigned` | `GET /repos/{owner}/{repo}/assignees/{assignee}` | [Check if a user can be assigned](https://docs.github.com/rest/issues/assignees#check-if-a-user-can-be-assigned) |
| `check_user_can_be_assigned_to_issue` | `GET /repos/{owner}/{repo}/issues/{issue_number}/assignees/{assignee}` | [Check if a user can be assigned to a issue](https://docs.github.com/rest/issues/assignees#check-if-a-user-can-be-assigned-to-a-issue) |
| `create` | `POST /repos/{owner}/{repo}/issues` | [Create an issue](https://docs.github.com/rest/issues/issues#create-an-issue) |
| `create_comment` | `POST /repos/{owner}/{repo}/issues/{issue_number}/comments` | [Create an issue comment](https://docs.github.com/rest/issues/comments#create-an-issue-comment) |
| `create_issue_artifact` | `POST /repos/{owner}/{repo}/issues/{issue_number}/artifacts` | [Create an issue artifact](https://docs.github.com/rest/issues/artifacts#create-an-issue-artifact) |
| `create_label` | `POST /repos/{owner}/{repo}/labels` | [Create a label](https://docs.github.com/rest/issues/labels#create-a-label) |
| `create_milestone` | `POST /repos/{owner}/{repo}/milestones` | [Create a milestone](https://docs.github.com/rest/issues/milestones#create-a-milestone) |
| `delete_comment` | `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}` | [Delete an issue comment](https://docs.github.com/rest/issues/comments#delete-an-issue-comment) |
| `delete_issue_artifact` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | [Delete an issue artifact](https://docs.github.com/rest/issues/artifacts#delete-an-issue-artifact) |
| `delete_issue_field_value` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values/{issue_field_id}` | [Delete an issue field value from an issue](https://docs.github.com/rest/issues/issue-field-values#delete-an-issue-field-value-from-an-issue) |
| `delete_label` | `DELETE /repos/{owner}/{repo}/labels/{name}` | [Delete a label](https://docs.github.com/rest/issues/labels#delete-a-label) |
| `delete_milestone` | `DELETE /repos/{owner}/{repo}/milestones/{milestone_number}` | [Delete a milestone](https://docs.github.com/rest/issues/milestones#delete-a-milestone) |
| `dismiss_suggestion` | `POST /repos/{owner}/{repo}/issues/{issue_number}/suggestions/{suggestion_id}/dismiss` | [Dismiss an issue suggestion](https://docs.github.com/rest/issues/issues#dismiss-an-issue-suggestion) |
| `get` | `GET /repos/{owner}/{repo}/issues/{issue_number}` | [Get an issue](https://docs.github.com/rest/issues/issues#get-an-issue) |
| `get_comment` | `GET /repos/{owner}/{repo}/issues/comments/{comment_id}` | [Get an issue comment](https://docs.github.com/rest/issues/comments#get-an-issue-comment) |
| `get_event` | `GET /repos/{owner}/{repo}/issues/events/{event_id}` | [Get an issue event](https://docs.github.com/rest/issues/events#get-an-issue-event) |
| `get_issue_artifact` | `GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | [Get an issue artifact](https://docs.github.com/rest/issues/artifacts#get-an-issue-artifact) |
| `get_label` | `GET /repos/{owner}/{repo}/labels/{name}` | [Get a label](https://docs.github.com/rest/issues/labels#get-a-label) |
| `get_milestone` | `GET /repos/{owner}/{repo}/milestones/{milestone_number}` | [Get a milestone](https://docs.github.com/rest/issues/milestones#get-a-milestone) |
| `get_parent` | `GET /repos/{owner}/{repo}/issues/{issue_number}/parent` | [Get parent issue](https://docs.github.com/rest/issues/sub-issues#get-parent-issue) |
| `list` | `GET /issues` | [List issues assigned to the authenticated user](https://docs.github.com/rest/issues/issues#list-issues-assigned-to-the-authenticated-user) |
| `list_assignees` | `GET /repos/{owner}/{repo}/assignees` | [List assignees](https://docs.github.com/rest/issues/assignees#list-assignees) |
| `list_comments` | `GET /repos/{owner}/{repo}/issues/{issue_number}/comments` | [List issue comments](https://docs.github.com/rest/issues/comments#list-issue-comments) |
| `list_comments_for_repo` | `GET /repos/{owner}/{repo}/issues/comments` | [List issue comments for a repository](https://docs.github.com/rest/issues/comments#list-issue-comments-for-a-repository) |
| `list_dependencies_blocked_by` | `GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by` | [List dependencies an issue is blocked by](https://docs.github.com/rest/issues/issue-dependencies#list-dependencies-an-issue-is-blocked-by) |
| `list_dependencies_blocking` | `GET /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocking` | [List dependencies an issue is blocking](https://docs.github.com/rest/issues/issue-dependencies#list-dependencies-an-issue-is-blocking) |
| `list_events` | `GET /repos/{owner}/{repo}/issues/{issue_number}/events` | [List issue events](https://docs.github.com/rest/issues/events#list-issue-events) |
| `list_events_for_repo` | `GET /repos/{owner}/{repo}/issues/events` | [List issue events for a repository](https://docs.github.com/rest/issues/events#list-issue-events-for-a-repository) |
| `list_events_for_timeline` | `GET /repos/{owner}/{repo}/issues/{issue_number}/timeline` | [List timeline events for an issue](https://docs.github.com/rest/issues/timeline#list-timeline-events-for-an-issue) |
| `list_for_authenticated_user` | `GET /user/issues` | [List user account issues assigned to the authenticated user](https://docs.github.com/rest/issues/issues#list-user-account-issues-assigned-to-the-authenticated-user) |
| `list_for_org` | `GET /orgs/{org}/issues` | [List organization issues assigned to the authenticated user](https://docs.github.com/rest/issues/issues#list-organization-issues-assigned-to-the-authenticated-user) |
| `list_for_repo` | `GET /repos/{owner}/{repo}/issues` | [List repository issues](https://docs.github.com/rest/issues/issues#list-repository-issues) |
| `list_issue_artifacts` | `GET /repos/{owner}/{repo}/issues/{issue_number}/artifacts` | [List issue artifacts](https://docs.github.com/rest/issues/artifacts#list-issue-artifacts) |
| `list_issue_field_values_for_issue` | `GET /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values` | [List issue field values for an issue](https://docs.github.com/rest/issues/issue-field-values#list-issue-field-values-for-an-issue) |
| `list_labels_for_milestone` | `GET /repos/{owner}/{repo}/milestones/{milestone_number}/labels` | [List labels for issues in a milestone](https://docs.github.com/rest/issues/labels#list-labels-for-issues-in-a-milestone) |
| `list_labels_for_repo` | `GET /repos/{owner}/{repo}/labels` | [List labels for a repository](https://docs.github.com/rest/issues/labels#list-labels-for-a-repository) |
| `list_labels_on_issue` | `GET /repos/{owner}/{repo}/issues/{issue_number}/labels` | [List labels for an issue](https://docs.github.com/rest/issues/labels#list-labels-for-an-issue) |
| `list_milestones` | `GET /repos/{owner}/{repo}/milestones` | [List milestones](https://docs.github.com/rest/issues/milestones#list-milestones) |
| `list_relates_to` | `GET /repos/{owner}/{repo}/issues/{issue_number}/relates_to` | [List issues related to an issue](https://docs.github.com/rest/issues/issues#list-issues-related-to-an-issue) |
| `list_sub_issues` | `GET /repos/{owner}/{repo}/issues/{issue_number}/sub_issues` | [List sub-issues](https://docs.github.com/rest/issues/sub-issues#list-sub-issues) |
| `list_suggestions` | `GET /repos/{owner}/{repo}/issues/{issue_number}/suggestions` | [List issue suggestions](https://docs.github.com/rest/issues/issues#list-issue-suggestions) |
| `lock` | `PUT /repos/{owner}/{repo}/issues/{issue_number}/lock` | [Lock an issue](https://docs.github.com/rest/issues/issues#lock-an-issue) |
| `pin_comment` | `PUT /repos/{owner}/{repo}/issues/comments/{comment_id}/pin` | [Pin an issue comment](https://docs.github.com/rest/issues/comments#pin-an-issue-comment) |
| `remove_all_labels` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels` | [Remove all labels from an issue](https://docs.github.com/rest/issues/labels#remove-all-labels-from-an-issue) |
| `remove_assignees` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/assignees` | [Remove assignees from an issue](https://docs.github.com/rest/issues/assignees#remove-assignees-from-an-issue) |
| `remove_dependency_blocked_by` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/dependencies/blocked_by/{issue_id}` | [Remove dependency an issue is blocked by](https://docs.github.com/rest/issues/issue-dependencies#remove-dependency-an-issue-is-blocked-by) |
| `remove_label` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/labels/{name}` | [Remove a label from an issue](https://docs.github.com/rest/issues/labels#remove-a-label-from-an-issue) |
| `remove_relates_to` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/relates_to/{issue_id}` | [Remove a related issue](https://docs.github.com/rest/issues/issues#remove-a-related-issue) |
| `remove_sub_issue` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/sub_issue` | [Remove sub-issue](https://docs.github.com/rest/issues/sub-issues#remove-sub-issue) |
| `reprioritize_sub_issue` | `PATCH /repos/{owner}/{repo}/issues/{issue_number}/sub_issues/priority` | [Reprioritize sub-issue](https://docs.github.com/rest/issues/sub-issues#reprioritize-sub-issue) |
| `set_issue_field_values` | `PUT /repos/{owner}/{repo}/issues/{issue_number}/issue-field-values` | [Set issue field values for an issue](https://docs.github.com/rest/issues/issue-field-values#set-issue-field-values-for-an-issue) |
| `set_labels` | `PUT /repos/{owner}/{repo}/issues/{issue_number}/labels` | [Set labels for an issue](https://docs.github.com/rest/issues/labels#set-labels-for-an-issue) |
| `unlock` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/lock` | [Unlock an issue](https://docs.github.com/rest/issues/issues#unlock-an-issue) |
| `unpin_comment` | `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/pin` | [Unpin an issue comment](https://docs.github.com/rest/issues/comments#unpin-an-issue-comment) |
| `update` | `PATCH /repos/{owner}/{repo}/issues/{issue_number}` | [Update an issue](https://docs.github.com/rest/issues/issues#update-an-issue) |
| `update_comment` | `PATCH /repos/{owner}/{repo}/issues/comments/{comment_id}` | [Update an issue comment](https://docs.github.com/rest/issues/comments#update-an-issue-comment) |
| `update_issue_artifact` | `PATCH /repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | [Update an issue artifact](https://docs.github.com/rest/issues/artifacts#update-an-issue-artifact) |
| `update_label` | `PATCH /repos/{owner}/{repo}/labels/{name}` | [Update a label](https://docs.github.com/rest/issues/labels#update-a-label) |
| `update_milestone` | `PATCH /repos/{owner}/{repo}/milestones/{milestone_number}` | [Update a milestone](https://docs.github.com/rest/issues/milestones#update-a-milestone) |

## licenses

| Method | HTTP | Summary |
| --- | --- | --- |
| `get` | `GET /licenses/{license}` | [Get a license](https://docs.github.com/rest/licenses/licenses#get-a-license) |
| `get_all_commonly_used` | `GET /licenses` | [Get all commonly used licenses](https://docs.github.com/rest/licenses/licenses#get-all-commonly-used-licenses) |
| `get_for_repo` | `GET /repos/{owner}/{repo}/license` | [Get the license for a repository](https://docs.github.com/rest/licenses/licenses#get-the-license-for-a-repository) |

## markdown

| Method | HTTP | Summary |
| --- | --- | --- |
| `render` | `POST /markdown` | [Render a Markdown document](https://docs.github.com/rest/markdown/markdown#render-a-markdown-document) |
| `render_raw` | `POST /markdown/raw` | [Render a Markdown document in raw mode](https://docs.github.com/rest/markdown/markdown#render-a-markdown-document-in-raw-mode) |

## meta

| Method | HTTP | Summary |
| --- | --- | --- |
| `get` | `GET /meta` | [Get GitHub Enterprise Cloud meta information](https://docs.github.com/rest/meta/meta#get-apiname-meta-information) |
| `get_all_versions` | `GET /versions` | [Get all API versions](https://docs.github.com/rest/meta/meta#get-all-api-versions) |
| `get_octocat` | `GET /octocat` | [Get Octocat](https://docs.github.com/rest/meta/meta#get-octocat) |
| `get_zen` | `GET /zen` | [Get the Zen of GitHub](https://docs.github.com/rest/meta/meta#get-the-zen-of-github) |
| `root` | `GET /` | [GitHub API Root](https://docs.github.com/rest/meta/meta#github-api-root) |

## migrations

| Method | HTTP | Summary |
| --- | --- | --- |
| `cancel_import` | `DELETE /repos/{owner}/{repo}/import` | [Cancel an import *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#cancel-an-import) |
| `delete_archive_for_authenticated_user` | `DELETE /user/migrations/{migration_id}/archive` | [Delete a user migration archive](https://docs.github.com/rest/migrations/users#delete-a-user-migration-archive) |
| `delete_archive_for_org` | `DELETE /orgs/{org}/migrations/{migration_id}/archive` | [Delete an organization migration archive](https://docs.github.com/rest/migrations/orgs#delete-an-organization-migration-archive) |
| `download_archive_for_org` | `GET /orgs/{org}/migrations/{migration_id}/archive` | [Download an organization migration archive](https://docs.github.com/rest/migrations/orgs#download-an-organization-migration-archive) |
| `get_archive_for_authenticated_user` | `GET /user/migrations/{migration_id}/archive` | [Download a user migration archive](https://docs.github.com/rest/migrations/users#download-a-user-migration-archive) |
| `get_commit_authors` | `GET /repos/{owner}/{repo}/import/authors` | [Get commit authors *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#get-commit-authors) |
| `get_import_status` | `GET /repos/{owner}/{repo}/import` | [Get an import status *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#get-an-import-status) |
| `get_large_files` | `GET /repos/{owner}/{repo}/import/large_files` | [Get large files *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#get-large-files) |
| `get_status_for_authenticated_user` | `GET /user/migrations/{migration_id}` | [Get a user migration status](https://docs.github.com/rest/migrations/users#get-a-user-migration-status) |
| `get_status_for_org` | `GET /orgs/{org}/migrations/{migration_id}` | [Get an organization migration status](https://docs.github.com/rest/migrations/orgs#get-an-organization-migration-status) |
| `list_for_authenticated_user` | `GET /user/migrations` | [List user migrations](https://docs.github.com/rest/migrations/users#list-user-migrations) |
| `list_for_org` | `GET /orgs/{org}/migrations` | [List organization migrations](https://docs.github.com/rest/migrations/orgs#list-organization-migrations) |
| `list_repos_for_authenticated_user` | `GET /user/migrations/{migration_id}/repositories` | [List repositories for a user migration](https://docs.github.com/rest/migrations/users#list-repositories-for-a-user-migration) |
| `list_repos_for_org` | `GET /orgs/{org}/migrations/{migration_id}/repositories` | [List repositories in an organization migration](https://docs.github.com/rest/migrations/orgs#list-repositories-in-an-organization-migration) |
| `map_commit_author` | `PATCH /repos/{owner}/{repo}/import/authors/{author_id}` | [Map a commit author *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#map-a-commit-author) |
| `set_lfs_preference` | `PATCH /repos/{owner}/{repo}/import/lfs` | [Update Git LFS preference *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#update-git-lfs-preference) |
| `start_for_authenticated_user` | `POST /user/migrations` | [Start a user migration](https://docs.github.com/rest/migrations/users#start-a-user-migration) |
| `start_for_org` | `POST /orgs/{org}/migrations` | [Start an organization migration](https://docs.github.com/rest/migrations/orgs#start-an-organization-migration) |
| `start_import` | `PUT /repos/{owner}/{repo}/import` | [Start an import *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#start-an-import) |
| `unlock_repo_for_authenticated_user` | `DELETE /user/migrations/{migration_id}/repos/{repo_name}/lock` | [Unlock a user repository](https://docs.github.com/rest/migrations/users#unlock-a-user-repository) |
| `unlock_repo_for_org` | `DELETE /orgs/{org}/migrations/{migration_id}/repos/{repo_name}/lock` | [Unlock an organization repository](https://docs.github.com/rest/migrations/orgs#unlock-an-organization-repository) |
| `update_import` | `PATCH /repos/{owner}/{repo}/import` | [Update an import *(deprecated)*](https://docs.github.com/rest/migrations/source-imports#update-an-import) |

## oidc

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_oidc_custom_property_inclusion_for_enterprise` | `POST /enterprises/{enterprise}/actions/oidc/customization/properties/repo` | [Create an OIDC custom property inclusion for an enterprise](https://docs.github.com/rest/actions/oidc#create-an-oidc-custom-property-inclusion-for-an-enterprise) |
| `create_oidc_custom_property_inclusion_for_org` | `POST /orgs/{org}/actions/oidc/customization/properties/repo` | [Create an OIDC custom property inclusion for an organization](https://docs.github.com/rest/actions/oidc#create-an-oidc-custom-property-inclusion-for-an-organization) |
| `delete_oidc_custom_property_inclusion_for_enterprise` | `DELETE /enterprises/{enterprise}/actions/oidc/customization/properties/repo/{custom_property_name}` | [Delete an OIDC custom property inclusion for an enterprise](https://docs.github.com/rest/actions/oidc#delete-an-oidc-custom-property-inclusion-for-an-enterprise) |
| `delete_oidc_custom_property_inclusion_for_org` | `DELETE /orgs/{org}/actions/oidc/customization/properties/repo/{custom_property_name}` | [Delete an OIDC custom property inclusion for an organization](https://docs.github.com/rest/actions/oidc#delete-an-oidc-custom-property-inclusion-for-an-organization) |
| `get_oidc_custom_sub_template_for_org` | `GET /orgs/{org}/actions/oidc/customization/sub` | [Get the customization template for an OIDC subject claim for an organization](https://docs.github.com/rest/actions/oidc#get-the-customization-template-for-an-oidc-subject-claim-for-an-organization) |
| `list_oidc_custom_property_inclusions_for_enterprise` | `GET /enterprises/{enterprise}/actions/oidc/customization/properties/repo` | [List OIDC custom property inclusions for an enterprise](https://docs.github.com/rest/actions/oidc#list-oidc-custom-property-inclusions-for-an-enterprise) |
| `list_oidc_custom_property_inclusions_for_org` | `GET /orgs/{org}/actions/oidc/customization/properties/repo` | [List OIDC custom property inclusions for an organization](https://docs.github.com/rest/actions/oidc#list-oidc-custom-property-inclusions-for-an-organization) |
| `update_oidc_custom_sub_template_for_org` | `PUT /orgs/{org}/actions/oidc/customization/sub` | [Set the customization template for an OIDC subject claim for an organization](https://docs.github.com/rest/actions/oidc#set-the-customization-template-for-an-oidc-subject-claim-for-an-organization) |

## orgs

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_security_manager_team` | `PUT /orgs/{org}/security-managers/teams/{team_slug}` | [Add a security manager team *(deprecated)*](https://docs.github.com/rest/orgs/security-managers#add-a-security-manager-team) |
| `assign_team_to_org_role` | `PUT /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}` | [Assign an organization role to a team](https://docs.github.com/rest/orgs/organization-roles#assign-an-organization-role-to-a-team) |
| `assign_user_to_org_role` | `PUT /orgs/{org}/organization-roles/users/{username}/{role_id}` | [Assign an organization role to a user](https://docs.github.com/rest/orgs/organization-roles#assign-an-organization-role-to-a-user) |
| `block_user` | `PUT /orgs/{org}/blocks/{username}` | [Block a user from an organization](https://docs.github.com/rest/orgs/blocking#block-a-user-from-an-organization) |
| `cancel_invitation` | `DELETE /orgs/{org}/invitations/{invitation_id}` | [Cancel an organization invitation](https://docs.github.com/rest/orgs/members#cancel-an-organization-invitation) |
| `check_blocked_user` | `GET /orgs/{org}/blocks/{username}` | [Check if a user is blocked by an organization](https://docs.github.com/rest/orgs/blocking#check-if-a-user-is-blocked-by-an-organization) |
| `check_membership_for_user` | `GET /orgs/{org}/members/{username}` | [Check organization membership for a user](https://docs.github.com/rest/orgs/members#check-organization-membership-for-a-user) |
| `check_public_membership_for_user` | `GET /orgs/{org}/public_members/{username}` | [Check public organization membership for a user](https://docs.github.com/rest/orgs/members#check-public-organization-membership-for-a-user) |
| `convert_member_to_outside_collaborator` | `PUT /orgs/{org}/outside_collaborators/{username}` | [Convert an organization member to outside collaborator](https://docs.github.com/rest/orgs/outside-collaborators#convert-an-organization-member-to-outside-collaborator) |
| `create_artifact_deployment_record` | `POST /orgs/{org}/artifacts/metadata/deployment-record` | [Create an artifact deployment record](https://docs.github.com/rest/orgs/artifact-metadata#create-an-artifact-deployment-record) |
| `create_artifact_storage_record` | `POST /orgs/{org}/artifacts/metadata/storage-record` | [Create artifact metadata storage record](https://docs.github.com/rest/orgs/artifact-metadata#create-artifact-metadata-storage-record) |
| `create_cluster_deployment_records_job` | `POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs` | [Create a cluster deployment records job](https://docs.github.com/rest/orgs/artifact-metadata#create-a-cluster-deployment-records-job) |
| `create_custom_organization_role` | `POST /orgs/{org}/organization-roles` | [Create a custom organization role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/organization-roles#create-a-custom-organization-role) |
| `create_custom_repo_role` | `POST /orgs/{org}/custom-repository-roles` | [Create a custom repository role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#create-a-custom-repository-role) |
| `create_custom_role` | `POST /orgs/{org}/custom_roles` | [Closing down - Create a custom role *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---create-a-custom-role) |
| `create_invitation` | `POST /orgs/{org}/invitations` | [Create an organization invitation](https://docs.github.com/rest/orgs/members#create-an-organization-invitation) |
| `create_issue_field` | `POST /orgs/{org}/issue-fields` | [Create issue field for an organization](https://docs.github.com/rest/orgs/issue-fields#create-issue-field-for-an-organization) |
| `create_issue_type` | `POST /orgs/{org}/issue-types` | [Create issue type for an organization](https://docs.github.com/rest/orgs/issue-types#create-issue-type-for-an-organization) |
| `create_webhook` | `POST /orgs/{org}/hooks` | [Create an organization webhook](https://docs.github.com/rest/orgs/webhooks#create-an-organization-webhook) |
| `custom_properties_for_orgs_create_or_update_organization_values` | `PATCH /organizations/{org}/org-properties/values` | [Create or update custom property values for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-properties-for-orgs#create-or-update-custom-property-values-for-an-organization) |
| `custom_properties_for_orgs_get_organization_values` | `GET /organizations/{org}/org-properties/values` | [Get all custom property values for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-properties-for-orgs#get-all-custom-property-values-for-an-organization) |
| `custom_properties_for_repos_create_or_update_organization_definition` | `PUT /orgs/{org}/properties/schema/{custom_property_name}` | [Create or update a custom property for an organization](https://docs.github.com/rest/orgs/custom-properties#create-or-update-a-custom-property-for-an-organization) |
| `custom_properties_for_repos_create_or_update_organization_definitions` | `PATCH /orgs/{org}/properties/schema` | [Create or update custom properties for an organization](https://docs.github.com/rest/orgs/custom-properties#create-or-update-custom-properties-for-an-organization) |
| `custom_properties_for_repos_create_or_update_organization_values` | `PATCH /orgs/{org}/properties/values` | [Create or update custom property values for organization repositories](https://docs.github.com/rest/orgs/custom-properties#create-or-update-custom-property-values-for-organization-repositories) |
| `custom_properties_for_repos_delete_organization_definition` | `DELETE /orgs/{org}/properties/schema/{custom_property_name}` | [Remove a custom property for an organization](https://docs.github.com/rest/orgs/custom-properties#remove-a-custom-property-for-an-organization) |
| `custom_properties_for_repos_get_organization_definition` | `GET /orgs/{org}/properties/schema/{custom_property_name}` | [Get a custom property for an organization](https://docs.github.com/rest/orgs/custom-properties#get-a-custom-property-for-an-organization) |
| `custom_properties_for_repos_get_organization_definitions` | `GET /orgs/{org}/properties/schema` | [Get all custom properties for an organization](https://docs.github.com/rest/orgs/custom-properties#get-all-custom-properties-for-an-organization) |
| `custom_properties_for_repos_get_organization_values` | `GET /orgs/{org}/properties/values` | [List custom property values for organization repositories](https://docs.github.com/rest/orgs/custom-properties#list-custom-property-values-for-organization-repositories) |
| `delete` | `DELETE /orgs/{org}` | [Delete an organization](https://docs.github.com/rest/orgs/orgs#delete-an-organization) |
| `delete_attestations_bulk` | `POST /orgs/{org}/attestations/delete-request` | [Delete attestations in bulk](https://docs.github.com/rest/orgs/attestations#delete-attestations-in-bulk) |
| `delete_attestations_by_id` | `DELETE /orgs/{org}/attestations/{attestation_id}` | [Delete attestations by ID](https://docs.github.com/rest/orgs/attestations#delete-attestations-by-id) |
| `delete_attestations_by_subject_digest` | `DELETE /orgs/{org}/attestations/digest/{subject_digest}` | [Delete attestations by subject digest](https://docs.github.com/rest/orgs/attestations#delete-attestations-by-subject-digest) |
| `delete_custom_organization_role` | `DELETE /orgs/{org}/organization-roles/{role_id}` | [Delete a custom organization role.](https://docs.github.com/enterprise-cloud@latest/rest/orgs/organization-roles#delete-a-custom-organization-role) |
| `delete_custom_repo_role` | `DELETE /orgs/{org}/custom-repository-roles/{role_id}` | [Delete a custom repository role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#delete-a-custom-repository-role) |
| `delete_custom_role` | `DELETE /orgs/{org}/custom_roles/{role_id}` | [Closing down - Delete a custom role *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---delete-a-custom-role) |
| `delete_issue_field` | `DELETE /orgs/{org}/issue-fields/{issue_field_id}` | [Delete issue field for an organization](https://docs.github.com/rest/orgs/issue-fields#delete-issue-field-for-an-organization) |
| `delete_issue_type` | `DELETE /orgs/{org}/issue-types/{issue_type_id}` | [Delete issue type for an organization](https://docs.github.com/rest/orgs/issue-types#delete-issue-type-for-an-organization) |
| `delete_webhook` | `DELETE /orgs/{org}/hooks/{hook_id}` | [Delete an organization webhook](https://docs.github.com/rest/orgs/webhooks#delete-an-organization-webhook) |
| `disable_selected_repository_immutable_releases_organization` | `DELETE /orgs/{org}/settings/immutable-releases/repositories/{repository_id}` | [Disable a selected repository for immutable releases in an organization](https://docs.github.com/rest/orgs/orgs#disable-a-selected-repository-for-immutable-releases-in-an-organization) |
| `enable_or_disable_security_product_on_all_org_repos` | `POST /orgs/{org}/{security_product}/{enablement}` | [Enable or disable a security feature for an organization *(deprecated)*](https://docs.github.com/rest/orgs/orgs#enable-or-disable-a-security-feature-for-an-organization) |
| `enable_selected_repository_immutable_releases_organization` | `PUT /orgs/{org}/settings/immutable-releases/repositories/{repository_id}` | [Enable a selected repository for immutable releases in an organization](https://docs.github.com/rest/orgs/orgs#enable-a-selected-repository-for-immutable-releases-in-an-organization) |
| `external_properties_for_repos_create_or_update_organization_values` | `PATCH /orgs/{org}/properties/installations/values` | [Create or update external custom property values for organization repositories](https://docs.github.com/rest/orgs/custom-properties#create-or-update-external-custom-property-values-for-organization-repositories) |
| `external_properties_for_repos_create_or_update_values_for_organization_property` | `PATCH /orgs/{org}/properties/installations/values/{property_name}` | [Create or update external custom property values for a property across organization repositories](https://docs.github.com/rest/orgs/custom-properties#create-or-update-external-custom-property-values-for-a-property-across-organization-repositories) |
| `external_properties_for_repos_delete_organization_values` | `DELETE /orgs/{org}/properties/installations/values/{property_name}` | [Remove all external custom property values for a property across all organization repositories](https://docs.github.com/rest/orgs/custom-properties#remove-all-external-custom-property-values-for-a-property-across-all-organization-repositories) |
| `external_properties_for_repos_get_organization_app_installations` | `GET /orgs/{org}/properties/installations` | [Get registered app installations for external custom properties](https://docs.github.com/rest/orgs/custom-properties#get-registered-app-installations-for-external-custom-properties) |
| `external_properties_for_repos_get_organization_definitions` | `GET /orgs/{org}/properties/installations/schema` | [Get all external custom properties for a GitHub App installation in an organization](https://docs.github.com/rest/orgs/custom-properties#get-all-external-custom-properties-for-a-github-app-installation-in-an-organization) |
| `external_properties_for_repos_register_organization_app_installation` | `POST /orgs/{org}/properties/installations` | [Register an app installation for external custom properties](https://docs.github.com/rest/orgs/custom-properties#register-an-app-installation-for-external-custom-properties) |
| `get` | `GET /orgs/{org}` | [Get an organization](https://docs.github.com/rest/orgs/orgs#get-an-organization) |
| `get_audit_log` | `GET /orgs/{org}/audit-log` | [Get the audit log for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#get-the-audit-log-for-an-organization) |
| `get_cluster_deployment_records_job` | `GET /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}/jobs/{job_id}` | [Get cluster deployment records job status](https://docs.github.com/rest/orgs/artifact-metadata#get-cluster-deployment-records-job-status) |
| `get_custom_repo_role` | `GET /orgs/{org}/custom-repository-roles/{role_id}` | [Get a custom repository role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#get-a-custom-repository-role) |
| `get_custom_role` | `GET /orgs/{org}/custom_roles/{role_id}` | [Closing down - Get a custom role *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---get-a-custom-role) |
| `get_immutable_releases_settings` | `GET /orgs/{org}/settings/immutable-releases` | [Get immutable releases settings for an organization](https://docs.github.com/rest/orgs/orgs#get-immutable-releases-settings-for-an-organization) |
| `get_immutable_releases_settings_repositories` | `GET /orgs/{org}/settings/immutable-releases/repositories` | [List selected repositories for immutable releases enforcement](https://docs.github.com/rest/orgs/orgs#list-selected-repositories-for-immutable-releases-enforcement) |
| `get_membership_for_authenticated_user` | `GET /user/memberships/orgs/{org}` | [Get an organization membership for the authenticated user](https://docs.github.com/rest/orgs/members#get-an-organization-membership-for-the-authenticated-user) |
| `get_membership_for_user` | `GET /orgs/{org}/memberships/{username}` | [Get organization membership for a user](https://docs.github.com/rest/orgs/members#get-organization-membership-for-a-user) |
| `get_org_role` | `GET /orgs/{org}/organization-roles/{role_id}` | [Get an organization role](https://docs.github.com/rest/orgs/organization-roles#get-an-organization-role) |
| `get_org_ruleset_history` | `GET /orgs/{org}/rulesets/{ruleset_id}/history` | [Get organization ruleset history](https://docs.github.com/rest/orgs/rules#get-organization-ruleset-history) |
| `get_org_ruleset_version` | `GET /orgs/{org}/rulesets/{ruleset_id}/history/{version_id}` | [Get organization ruleset version](https://docs.github.com/rest/orgs/rules#get-organization-ruleset-version) |
| `get_webhook` | `GET /orgs/{org}/hooks/{hook_id}` | [Get an organization webhook](https://docs.github.com/rest/orgs/webhooks#get-an-organization-webhook) |
| `get_webhook_config_for_org` | `GET /orgs/{org}/hooks/{hook_id}/config` | [Get a webhook configuration for an organization](https://docs.github.com/rest/orgs/webhooks#get-a-webhook-configuration-for-an-organization) |
| `get_webhook_delivery` | `GET /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}` | [Get a webhook delivery for an organization webhook](https://docs.github.com/rest/orgs/webhooks#get-a-webhook-delivery-for-an-organization-webhook) |
| `list` | `GET /organizations` | [List organizations](https://docs.github.com/rest/orgs/orgs#list-organizations) |
| `list_app_installations` | `GET /orgs/{org}/installations` | [List app installations for an organization](https://docs.github.com/rest/orgs/orgs#list-app-installations-for-an-organization) |
| `list_artifact_deployment_records` | `GET /orgs/{org}/artifacts/{subject_digest}/metadata/deployment-records` | [List artifact deployment records](https://docs.github.com/rest/orgs/artifact-metadata#list-artifact-deployment-records) |
| `list_artifact_storage_records` | `GET /orgs/{org}/artifacts/{subject_digest}/metadata/storage-records` | [List artifact storage records](https://docs.github.com/rest/orgs/artifact-metadata#list-artifact-storage-records) |
| `list_attestation_repositories` | `GET /orgs/{org}/attestations/repositories` | [List attestation repositories](https://docs.github.com/rest/orgs/attestations#list-attestation-repositories) |
| `list_attestations` | `GET /orgs/{org}/attestations/{subject_digest}` | [List attestations](https://docs.github.com/rest/orgs/attestations#list-attestations) |
| `list_attestations_bulk` | `POST /orgs/{org}/attestations/bulk-list` | [List attestations by bulk subject digests](https://docs.github.com/rest/orgs/attestations#list-attestations-by-bulk-subject-digests) |
| `list_blocked_users` | `GET /orgs/{org}/blocks` | [List users blocked by an organization](https://docs.github.com/rest/orgs/blocking#list-users-blocked-by-an-organization) |
| `list_custom_repo_roles` | `GET /orgs/{org}/custom-repository-roles` | [List custom repository roles in an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#list-custom-repository-roles-in-an-organization) |
| `list_custom_roles` | `GET /organizations/{organization_id}/custom_roles` | [Closing down - List custom repository roles in an organization *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---list-custom-repository-roles-in-an-organization) |
| `list_failed_invitations` | `GET /orgs/{org}/failed_invitations` | [List failed organization invitations](https://docs.github.com/rest/orgs/members#list-failed-organization-invitations) |
| `list_fine_grained_permissions` | `GET /orgs/{org}/fine_grained_permissions` | [Closing down - List fine-grained permissions for an organization *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---list-fine-grained-permissions-for-an-organization) |
| `list_for_authenticated_user` | `GET /user/orgs` | [List organizations for the authenticated user](https://docs.github.com/rest/orgs/orgs#list-organizations-for-the-authenticated-user) |
| `list_for_user` | `GET /users/{username}/orgs` | [List organizations for a user](https://docs.github.com/rest/orgs/orgs#list-organizations-for-a-user) |
| `list_invitation_teams` | `GET /orgs/{org}/invitations/{invitation_id}/teams` | [List organization invitation teams](https://docs.github.com/rest/orgs/members#list-organization-invitation-teams) |
| `list_issue_fields` | `GET /orgs/{org}/issue-fields` | [List issue fields for an organization](https://docs.github.com/rest/orgs/issue-fields#list-issue-fields-for-an-organization) |
| `list_issue_types` | `GET /orgs/{org}/issue-types` | [List issue types for an organization](https://docs.github.com/rest/orgs/issue-types#list-issue-types-for-an-organization) |
| `list_members` | `GET /orgs/{org}/members` | [List organization members](https://docs.github.com/rest/orgs/members#list-organization-members) |
| `list_memberships_for_authenticated_user` | `GET /user/memberships/orgs` | [List organization memberships for the authenticated user](https://docs.github.com/rest/orgs/members#list-organization-memberships-for-the-authenticated-user) |
| `list_org_role_teams` | `GET /orgs/{org}/organization-roles/{role_id}/teams` | [List teams that are assigned to an organization role](https://docs.github.com/rest/orgs/organization-roles#list-teams-that-are-assigned-to-an-organization-role) |
| `list_org_role_users` | `GET /orgs/{org}/organization-roles/{role_id}/users` | [List users that are assigned to an organization role](https://docs.github.com/rest/orgs/organization-roles#list-users-that-are-assigned-to-an-organization-role) |
| `list_org_roles` | `GET /orgs/{org}/organization-roles` | [Get all organization roles for an organization](https://docs.github.com/rest/orgs/organization-roles#get-all-organization-roles-for-an-organization) |
| `list_organization_fine_grained_permissions` | `GET /orgs/{org}/organization-fine-grained-permissions` | [List organization fine-grained permissions for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/organization-roles#list-organization-fine-grained-permissions-for-an-organization) |
| `list_outside_collaborators` | `GET /orgs/{org}/outside_collaborators` | [List outside collaborators for an organization](https://docs.github.com/rest/orgs/outside-collaborators#list-outside-collaborators-for-an-organization) |
| `list_pat_grant_repositories` | `GET /orgs/{org}/personal-access-tokens/{pat_id}/repositories` | [List repositories a fine-grained personal access token has access to](https://docs.github.com/rest/orgs/personal-access-tokens#list-repositories-a-fine-grained-personal-access-token-has-access-to) |
| `list_pat_grant_request_repositories` | `GET /orgs/{org}/personal-access-token-requests/{pat_request_id}/repositories` | [List repositories requested to be accessed by a fine-grained personal access token](https://docs.github.com/rest/orgs/personal-access-tokens#list-repositories-requested-to-be-accessed-by-a-fine-grained-personal-access-token) |
| `list_pat_grant_requests` | `GET /orgs/{org}/personal-access-token-requests` | [List requests to access organization resources with fine-grained personal access tokens](https://docs.github.com/rest/orgs/personal-access-tokens#list-requests-to-access-organization-resources-with-fine-grained-personal-access-tokens) |
| `list_pat_grants` | `GET /orgs/{org}/personal-access-tokens` | [List fine-grained personal access tokens with access to organization resources](https://docs.github.com/rest/orgs/personal-access-tokens#list-fine-grained-personal-access-tokens-with-access-to-organization-resources) |
| `list_pending_invitations` | `GET /orgs/{org}/invitations` | [List pending organization invitations](https://docs.github.com/rest/orgs/members#list-pending-organization-invitations) |
| `list_public_members` | `GET /orgs/{org}/public_members` | [List public organization members](https://docs.github.com/rest/orgs/members#list-public-organization-members) |
| `list_push_bypass_requests` | `GET /orgs/{org}/bypass-requests/push-rules` | [List push rule bypass requests within an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/bypass-requests#list-push-rule-bypass-requests-within-an-organization) |
| `list_repo_fine_grained_permissions` | `GET /orgs/{org}/repository-fine-grained-permissions` | [List repository fine-grained permissions for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#list-repository-fine-grained-permissions-for-an-organization) |
| `list_saml_sso_authorizations` | `GET /orgs/{org}/credential-authorizations` | [List SAML SSO authorizations for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#list-saml-sso-authorizations-for-an-organization) |
| `list_security_manager_teams` | `GET /orgs/{org}/security-managers` | [List security manager teams *(deprecated)*](https://docs.github.com/rest/orgs/security-managers#list-security-manager-teams) |
| `list_webhook_deliveries` | `GET /orgs/{org}/hooks/{hook_id}/deliveries` | [List deliveries for an organization webhook](https://docs.github.com/rest/orgs/webhooks#list-deliveries-for-an-organization-webhook) |
| `list_webhooks` | `GET /orgs/{org}/hooks` | [List organization webhooks](https://docs.github.com/rest/orgs/webhooks#list-organization-webhooks) |
| `patch_custom_organization_role` | `PATCH /orgs/{org}/organization-roles/{role_id}` | [Update a custom organization role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/organization-roles#update-a-custom-organization-role) |
| `ping_webhook` | `POST /orgs/{org}/hooks/{hook_id}/pings` | [Ping an organization webhook](https://docs.github.com/rest/orgs/webhooks#ping-an-organization-webhook) |
| `redeliver_webhook_delivery` | `POST /orgs/{org}/hooks/{hook_id}/deliveries/{delivery_id}/attempts` | [Redeliver a delivery for an organization webhook](https://docs.github.com/rest/orgs/webhooks#redeliver-a-delivery-for-an-organization-webhook) |
| `remove_member` | `DELETE /orgs/{org}/members/{username}` | [Remove an organization member](https://docs.github.com/rest/orgs/members#remove-an-organization-member) |
| `remove_membership_for_user` | `DELETE /orgs/{org}/memberships/{username}` | [Remove organization membership for a user](https://docs.github.com/rest/orgs/members#remove-organization-membership-for-a-user) |
| `remove_outside_collaborator` | `DELETE /orgs/{org}/outside_collaborators/{username}` | [Remove outside collaborator from an organization](https://docs.github.com/rest/orgs/outside-collaborators#remove-outside-collaborator-from-an-organization) |
| `remove_public_membership_for_authenticated_user` | `DELETE /orgs/{org}/public_members/{username}` | [Remove public organization membership for the authenticated user](https://docs.github.com/rest/orgs/members#remove-public-organization-membership-for-the-authenticated-user) |
| `remove_saml_sso_authorization` | `DELETE /orgs/{org}/credential-authorizations/{credential_id}` | [Remove a SAML SSO authorization for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#remove-a-saml-sso-authorization-for-an-organization) |
| `remove_security_manager_team` | `DELETE /orgs/{org}/security-managers/teams/{team_slug}` | [Remove a security manager team *(deprecated)*](https://docs.github.com/rest/orgs/security-managers#remove-a-security-manager-team) |
| `review_pat_grant_request` | `POST /orgs/{org}/personal-access-token-requests/{pat_request_id}` | [Review a request to access organization resources with a fine-grained personal access token](https://docs.github.com/rest/orgs/personal-access-tokens#review-a-request-to-access-organization-resources-with-a-fine-grained-personal-access-token) |
| `review_pat_grant_requests_in_bulk` | `POST /orgs/{org}/personal-access-token-requests` | [Review requests to access organization resources with fine-grained personal access tokens](https://docs.github.com/rest/orgs/personal-access-tokens#review-requests-to-access-organization-resources-with-fine-grained-personal-access-tokens) |
| `revoke_all_credential_authorizations` | `POST /orgs/{org}/credential-authorizations/revoke-all` | [Revoke all credential authorizations for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#revoke-all-credential-authorizations-for-an-organization) |
| `revoke_all_org_roles_team` | `DELETE /orgs/{org}/organization-roles/teams/{team_slug}` | [Remove all organization roles for a team](https://docs.github.com/rest/orgs/organization-roles#remove-all-organization-roles-for-a-team) |
| `revoke_all_org_roles_user` | `DELETE /orgs/{org}/organization-roles/users/{username}` | [Remove all organization roles for a user](https://docs.github.com/rest/orgs/organization-roles#remove-all-organization-roles-for-a-user) |
| `revoke_credential_authorizations_for_user` | `POST /orgs/{org}/credential-authorizations/{username}/revoke` | [Revoke credential authorizations for a user in an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#revoke-credential-authorizations-for-a-user-in-an-organization) |
| `revoke_credential_type` | `POST /orgs/{org}/credential-authorizations/revoke-credential-type` | [Revoke a single credential type for an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#revoke-a-single-credential-type-for-an-organization) |
| `revoke_credential_type_for_user` | `POST /orgs/{org}/credential-authorizations/{username}/revoke-credential-type` | [Revoke a single credential type for a user in an organization](https://docs.github.com/enterprise-cloud@latest/rest/orgs/orgs#revoke-a-single-credential-type-for-a-user-in-an-organization) |
| `revoke_org_role_team` | `DELETE /orgs/{org}/organization-roles/teams/{team_slug}/{role_id}` | [Remove an organization role from a team](https://docs.github.com/rest/orgs/organization-roles#remove-an-organization-role-from-a-team) |
| `revoke_org_role_user` | `DELETE /orgs/{org}/organization-roles/users/{username}/{role_id}` | [Remove an organization role from a user](https://docs.github.com/rest/orgs/organization-roles#remove-an-organization-role-from-a-user) |
| `set_cluster_deployment_records` | `POST /orgs/{org}/artifacts/metadata/deployment-record/cluster/{cluster}` | [Set cluster deployment records](https://docs.github.com/rest/orgs/artifact-metadata#set-cluster-deployment-records) |
| `set_immutable_releases_settings` | `PUT /orgs/{org}/settings/immutable-releases` | [Set immutable releases settings for an organization](https://docs.github.com/rest/orgs/orgs#set-immutable-releases-settings-for-an-organization) |
| `set_immutable_releases_settings_repositories` | `PUT /orgs/{org}/settings/immutable-releases/repositories` | [Set selected repositories for immutable releases enforcement](https://docs.github.com/rest/orgs/orgs#set-selected-repositories-for-immutable-releases-enforcement) |
| `set_membership_for_user` | `PUT /orgs/{org}/memberships/{username}` | [Set organization membership for a user](https://docs.github.com/rest/orgs/members#set-organization-membership-for-a-user) |
| `set_public_membership_for_authenticated_user` | `PUT /orgs/{org}/public_members/{username}` | [Set public organization membership for the authenticated user](https://docs.github.com/rest/orgs/members#set-public-organization-membership-for-the-authenticated-user) |
| `unblock_user` | `DELETE /orgs/{org}/blocks/{username}` | [Unblock a user from an organization](https://docs.github.com/rest/orgs/blocking#unblock-a-user-from-an-organization) |
| `update` | `PATCH /orgs/{org}` | [Update an organization](https://docs.github.com/rest/orgs/orgs#update-an-organization) |
| `update_custom_repo_role` | `PATCH /orgs/{org}/custom-repository-roles/{role_id}` | [Update a custom repository role](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#update-a-custom-repository-role) |
| `update_custom_role` | `PATCH /orgs/{org}/custom_roles/{role_id}` | [Closing down - Update a custom role *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/orgs/custom-roles#closing-down---update-a-custom-role) |
| `update_issue_field` | `PATCH /orgs/{org}/issue-fields/{issue_field_id}` | [Update issue field for an organization](https://docs.github.com/rest/orgs/issue-fields#update-issue-field-for-an-organization) |
| `update_issue_type` | `PUT /orgs/{org}/issue-types/{issue_type_id}` | [Update issue type for an organization](https://docs.github.com/rest/orgs/issue-types#update-issue-type-for-an-organization) |
| `update_membership_for_authenticated_user` | `PATCH /user/memberships/orgs/{org}` | [Update an organization membership for the authenticated user](https://docs.github.com/rest/orgs/members#update-an-organization-membership-for-the-authenticated-user) |
| `update_pat_access` | `POST /orgs/{org}/personal-access-tokens/{pat_id}` | [Update the access a fine-grained personal access token has to organization resources](https://docs.github.com/rest/orgs/personal-access-tokens#update-the-access-a-fine-grained-personal-access-token-has-to-organization-resources) |
| `update_pat_accesses` | `POST /orgs/{org}/personal-access-tokens` | [Update the access to organization resources via fine-grained personal access tokens](https://docs.github.com/rest/orgs/personal-access-tokens#update-the-access-to-organization-resources-via-fine-grained-personal-access-tokens) |
| `update_webhook` | `PATCH /orgs/{org}/hooks/{hook_id}` | [Update an organization webhook](https://docs.github.com/rest/orgs/webhooks#update-an-organization-webhook) |
| `update_webhook_config_for_org` | `PATCH /orgs/{org}/hooks/{hook_id}/config` | [Update a webhook configuration for an organization](https://docs.github.com/rest/orgs/webhooks#update-a-webhook-configuration-for-an-organization) |

## packages

| Method | HTTP | Summary |
| --- | --- | --- |
| `delete_package_for_authenticated_user` | `DELETE /user/packages/{package_type}/{package_name}` | [Delete a package for the authenticated user](https://docs.github.com/rest/packages/packages#delete-a-package-for-the-authenticated-user) |
| `delete_package_for_org` | `DELETE /orgs/{org}/packages/{package_type}/{package_name}` | [Delete a package for an organization](https://docs.github.com/rest/packages/packages#delete-a-package-for-an-organization) |
| `delete_package_for_user` | `DELETE /users/{username}/packages/{package_type}/{package_name}` | [Delete a package for a user](https://docs.github.com/rest/packages/packages#delete-a-package-for-a-user) |
| `delete_package_version_for_authenticated_user` | `DELETE /user/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Delete a package version for the authenticated user](https://docs.github.com/rest/packages/packages#delete-a-package-version-for-the-authenticated-user) |
| `delete_package_version_for_org` | `DELETE /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Delete package version for an organization](https://docs.github.com/rest/packages/packages#delete-package-version-for-an-organization) |
| `delete_package_version_for_user` | `DELETE /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Delete package version for a user](https://docs.github.com/rest/packages/packages#delete-package-version-for-a-user) |
| `get_all_package_versions_for_package_owned_by_authenticated_user` | `GET /user/packages/{package_type}/{package_name}/versions` | [List package versions for a package owned by the authenticated user](https://docs.github.com/rest/packages/packages#list-package-versions-for-a-package-owned-by-the-authenticated-user) |
| `get_all_package_versions_for_package_owned_by_org` | `GET /orgs/{org}/packages/{package_type}/{package_name}/versions` | [List package versions for a package owned by an organization](https://docs.github.com/rest/packages/packages#list-package-versions-for-a-package-owned-by-an-organization) |
| `get_all_package_versions_for_package_owned_by_user` | `GET /users/{username}/packages/{package_type}/{package_name}/versions` | [List package versions for a package owned by a user](https://docs.github.com/rest/packages/packages#list-package-versions-for-a-package-owned-by-a-user) |
| `get_package_for_authenticated_user` | `GET /user/packages/{package_type}/{package_name}` | [Get a package for the authenticated user](https://docs.github.com/rest/packages/packages#get-a-package-for-the-authenticated-user) |
| `get_package_for_organization` | `GET /orgs/{org}/packages/{package_type}/{package_name}` | [Get a package for an organization](https://docs.github.com/rest/packages/packages#get-a-package-for-an-organization) |
| `get_package_for_user` | `GET /users/{username}/packages/{package_type}/{package_name}` | [Get a package for a user](https://docs.github.com/rest/packages/packages#get-a-package-for-a-user) |
| `get_package_version_for_authenticated_user` | `GET /user/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Get a package version for the authenticated user](https://docs.github.com/rest/packages/packages#get-a-package-version-for-the-authenticated-user) |
| `get_package_version_for_organization` | `GET /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Get a package version for an organization](https://docs.github.com/rest/packages/packages#get-a-package-version-for-an-organization) |
| `get_package_version_for_user` | `GET /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}` | [Get a package version for a user](https://docs.github.com/rest/packages/packages#get-a-package-version-for-a-user) |
| `list_docker_migration_conflicting_packages_for_authenticated_user` | `GET /user/docker/conflicts` | [Get list of conflicting packages during Docker migration for authenticated-user](https://docs.github.com/rest/packages/packages#get-list-of-conflicting-packages-during-docker-migration-for-authenticated-user) |
| `list_docker_migration_conflicting_packages_for_organization` | `GET /orgs/{org}/docker/conflicts` | [Get list of conflicting packages during Docker migration for organization](https://docs.github.com/rest/packages/packages#get-list-of-conflicting-packages-during-docker-migration-for-organization) |
| `list_docker_migration_conflicting_packages_for_user` | `GET /users/{username}/docker/conflicts` | [Get list of conflicting packages during Docker migration for user](https://docs.github.com/rest/packages/packages#get-list-of-conflicting-packages-during-docker-migration-for-user) |
| `list_packages_for_authenticated_user` | `GET /user/packages` | [List packages for the authenticated user's namespace](https://docs.github.com/rest/packages/packages#list-packages-for-the-authenticated-users-namespace) |
| `list_packages_for_organization` | `GET /orgs/{org}/packages` | [List packages for an organization](https://docs.github.com/rest/packages/packages#list-packages-for-an-organization) |
| `list_packages_for_user` | `GET /users/{username}/packages` | [List packages for a user](https://docs.github.com/rest/packages/packages#list-packages-for-a-user) |
| `restore_package_for_authenticated_user` | `POST /user/packages/{package_type}/{package_name}/restore` | [Restore a package for the authenticated user](https://docs.github.com/rest/packages/packages#restore-a-package-for-the-authenticated-user) |
| `restore_package_for_org` | `POST /orgs/{org}/packages/{package_type}/{package_name}/restore` | [Restore a package for an organization](https://docs.github.com/rest/packages/packages#restore-a-package-for-an-organization) |
| `restore_package_for_user` | `POST /users/{username}/packages/{package_type}/{package_name}/restore` | [Restore a package for a user](https://docs.github.com/rest/packages/packages#restore-a-package-for-a-user) |
| `restore_package_version_for_authenticated_user` | `POST /user/packages/{package_type}/{package_name}/versions/{package_version_id}/restore` | [Restore a package version for the authenticated user](https://docs.github.com/rest/packages/packages#restore-a-package-version-for-the-authenticated-user) |
| `restore_package_version_for_org` | `POST /orgs/{org}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore` | [Restore package version for an organization](https://docs.github.com/rest/packages/packages#restore-package-version-for-an-organization) |
| `restore_package_version_for_user` | `POST /users/{username}/packages/{package_type}/{package_name}/versions/{package_version_id}/restore` | [Restore package version for a user](https://docs.github.com/rest/packages/packages#restore-package-version-for-a-user) |

## private_registries

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_org_private_registry` | `POST /orgs/{org}/private-registries` | [Create a private registry for an organization](https://docs.github.com/rest/private-registries/organization-configurations#create-a-private-registry-for-an-organization) |
| `delete_org_private_registry` | `DELETE /orgs/{org}/private-registries/{secret_name}` | [Delete a private registry for an organization](https://docs.github.com/rest/private-registries/organization-configurations#delete-a-private-registry-for-an-organization) |
| `get_org_private_registry` | `GET /orgs/{org}/private-registries/{secret_name}` | [Get a private registry for an organization](https://docs.github.com/rest/private-registries/organization-configurations#get-a-private-registry-for-an-organization) |
| `get_org_public_key` | `GET /orgs/{org}/private-registries/public-key` | [Get private registries public key for an organization](https://docs.github.com/rest/private-registries/organization-configurations#get-private-registries-public-key-for-an-organization) |
| `list_org_private_registries` | `GET /orgs/{org}/private-registries` | [List private registries for an organization](https://docs.github.com/rest/private-registries/organization-configurations#list-private-registries-for-an-organization) |
| `update_org_private_registry` | `PATCH /orgs/{org}/private-registries/{secret_name}` | [Update a private registry for an organization](https://docs.github.com/rest/private-registries/organization-configurations#update-a-private-registry-for-an-organization) |

## projects

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_field_for_org` | `POST /orgs/{org}/projectsV2/{project_number}/fields` | [Add a field to an organization-owned project.](https://docs.github.com/rest/projects/fields#add-a-field-to-an-organization-owned-project) |
| `add_field_for_user` | `POST /users/{username}/projectsV2/{project_number}/fields` | [Add field to user owned project](https://docs.github.com/rest/projects/fields#add-field-to-user-owned-project) |
| `add_item_for_org` | `POST /orgs/{org}/projectsV2/{project_number}/items` | [Add item to organization owned project](https://docs.github.com/rest/projects/items#add-item-to-organization-owned-project) |
| `add_item_for_user` | `POST /users/{username}/projectsV2/{project_number}/items` | [Add item to user owned project](https://docs.github.com/rest/projects/items#add-item-to-user-owned-project) |
| `create_draft_item_for_authenticated_user` | `POST /user/{user_id}/projectsV2/{project_number}/drafts` | [Create draft item for user owned project](https://docs.github.com/rest/projects/drafts#create-draft-item-for-user-owned-project) |
| `create_draft_item_for_org` | `POST /orgs/{org}/projectsV2/{project_number}/drafts` | [Create draft item for organization owned project](https://docs.github.com/rest/projects/drafts#create-draft-item-for-organization-owned-project) |
| `create_view_for_org` | `POST /orgs/{org}/projectsV2/{project_number}/views` | [Create a view for an organization-owned project](https://docs.github.com/rest/projects/views#create-a-view-for-an-organization-owned-project) |
| `create_view_for_user` | `POST /users/{user_id}/projectsV2/{project_number}/views` | [Create a view for a user-owned project](https://docs.github.com/rest/projects/views#create-a-view-for-a-user-owned-project) |
| `delete_item_for_org` | `DELETE /orgs/{org}/projectsV2/{project_number}/items/{item_id}` | [Delete project item for organization](https://docs.github.com/rest/projects/items#delete-project-item-for-organization) |
| `delete_item_for_user` | `DELETE /users/{username}/projectsV2/{project_number}/items/{item_id}` | [Delete project item for user](https://docs.github.com/rest/projects/items#delete-project-item-for-user) |
| `get_field_for_org` | `GET /orgs/{org}/projectsV2/{project_number}/fields/{field_id}` | [Get project field for organization](https://docs.github.com/rest/projects/fields#get-project-field-for-organization) |
| `get_field_for_user` | `GET /users/{username}/projectsV2/{project_number}/fields/{field_id}` | [Get project field for user](https://docs.github.com/rest/projects/fields#get-project-field-for-user) |
| `get_for_org` | `GET /orgs/{org}/projectsV2/{project_number}` | [Get project for organization](https://docs.github.com/rest/projects/projects#get-project-for-organization) |
| `get_for_user` | `GET /users/{username}/projectsV2/{project_number}` | [Get project for user](https://docs.github.com/rest/projects/projects#get-project-for-user) |
| `get_org_item` | `GET /orgs/{org}/projectsV2/{project_number}/items/{item_id}` | [Get an item for an organization owned project](https://docs.github.com/rest/projects/items#get-an-item-for-an-organization-owned-project) |
| `get_user_item` | `GET /users/{username}/projectsV2/{project_number}/items/{item_id}` | [Get an item for a user owned project](https://docs.github.com/rest/projects/items#get-an-item-for-a-user-owned-project) |
| `list_fields_for_org` | `GET /orgs/{org}/projectsV2/{project_number}/fields` | [List project fields for organization](https://docs.github.com/rest/projects/fields#list-project-fields-for-organization) |
| `list_fields_for_user` | `GET /users/{username}/projectsV2/{project_number}/fields` | [List project fields for user](https://docs.github.com/rest/projects/fields#list-project-fields-for-user) |
| `list_for_org` | `GET /orgs/{org}/projectsV2` | [List projects for organization](https://docs.github.com/rest/projects/projects#list-projects-for-organization) |
| `list_for_user` | `GET /users/{username}/projectsV2` | [List projects for user](https://docs.github.com/rest/projects/projects#list-projects-for-user) |
| `list_items_for_org` | `GET /orgs/{org}/projectsV2/{project_number}/items` | [List items for an organization owned project](https://docs.github.com/rest/projects/items#list-items-for-an-organization-owned-project) |
| `list_items_for_user` | `GET /users/{username}/projectsV2/{project_number}/items` | [List items for a user owned project](https://docs.github.com/rest/projects/items#list-items-for-a-user-owned-project) |
| `list_view_items_for_org` | `GET /orgs/{org}/projectsV2/{project_number}/views/{view_number}/items` | [List items for an organization project view](https://docs.github.com/rest/projects/items#list-items-for-an-organization-project-view) |
| `list_view_items_for_user` | `GET /users/{username}/projectsV2/{project_number}/views/{view_number}/items` | [List items for a user project view](https://docs.github.com/rest/projects/items#list-items-for-a-user-project-view) |
| `update_item_for_org` | `PATCH /orgs/{org}/projectsV2/{project_number}/items/{item_id}` | [Update project item for organization](https://docs.github.com/rest/projects/items#update-project-item-for-organization) |
| `update_item_for_user` | `PATCH /users/{username}/projectsV2/{project_number}/items/{item_id}` | [Update project item for user](https://docs.github.com/rest/projects/items#update-project-item-for-user) |

## pull_request_stacks

| Method | HTTP | Summary |
| --- | --- | --- |
| `add` | `POST /repos/{owner}/{repo}/stacks/{stack_number}/add` | [Add pull requests to a pull request stack](https://docs.github.com/rest/pulls/stacks#add-pull-requests-to-a-pull-request-stack) |
| `create` | `POST /repos/{owner}/{repo}/stacks` | [Create a pull request stack](https://docs.github.com/rest/pulls/stacks#create-a-pull-request-stack) |
| `get` | `GET /repos/{owner}/{repo}/stacks/{stack_number}` | [Get a pull request stack](https://docs.github.com/rest/pulls/stacks#get-a-pull-request-stack) |
| `list` | `GET /repos/{owner}/{repo}/stacks` | [List pull request stacks](https://docs.github.com/rest/pulls/stacks#list-pull-request-stacks) |
| `unstack` | `POST /repos/{owner}/{repo}/stacks/{stack_number}/unstack` | [Remove pull requests from a pull request stack](https://docs.github.com/rest/pulls/stacks#remove-pull-requests-from-a-pull-request-stack) |

## pulls

| Method | HTTP | Summary |
| --- | --- | --- |
| `check_if_merged` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/merge` | [Check if a pull request has been merged](https://docs.github.com/rest/pulls/pulls#check-if-a-pull-request-has-been-merged) |
| `create` | `POST /repos/{owner}/{repo}/pulls` | [Create a pull request](https://docs.github.com/rest/pulls/pulls#create-a-pull-request) |
| `create_reply_for_review_comment` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments/{comment_id}/replies` | [Create a reply for a review comment](https://docs.github.com/rest/pulls/comments#create-a-reply-for-a-review-comment) |
| `create_review` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews` | [Create a review for a pull request](https://docs.github.com/rest/pulls/reviews#create-a-review-for-a-pull-request) |
| `create_review_comment` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/comments` | [Create a review comment for a pull request](https://docs.github.com/rest/pulls/comments#create-a-review-comment-for-a-pull-request) |
| `delete_pending_review` | `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}` | [Delete a pending review for a pull request](https://docs.github.com/rest/pulls/reviews#delete-a-pending-review-for-a-pull-request) |
| `delete_review_comment` | `DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}` | [Delete a review comment for a pull request](https://docs.github.com/rest/pulls/comments#delete-a-review-comment-for-a-pull-request) |
| `dismiss_review` | `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/dismissals` | [Dismiss a review for a pull request](https://docs.github.com/rest/pulls/reviews#dismiss-a-review-for-a-pull-request) |
| `get` | `GET /repos/{owner}/{repo}/pulls/{pull_number}` | [Get a pull request](https://docs.github.com/rest/pulls/pulls#get-a-pull-request) |
| `get_merge_async_result` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/merge-async/{uuid}` | [Get the result of an asynchronous merge](https://docs.github.com/rest/pulls/pulls#get-the-result-of-an-asynchronous-merge) |
| `get_review` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}` | [Get a review for a pull request](https://docs.github.com/rest/pulls/reviews#get-a-review-for-a-pull-request) |
| `get_review_comment` | `GET /repos/{owner}/{repo}/pulls/comments/{comment_id}` | [Get a review comment for a pull request](https://docs.github.com/rest/pulls/comments#get-a-review-comment-for-a-pull-request) |
| `list` | `GET /repos/{owner}/{repo}/pulls` | [List pull requests](https://docs.github.com/rest/pulls/pulls#list-pull-requests) |
| `list_comments_for_review` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/comments` | [List comments for a pull request review](https://docs.github.com/rest/pulls/reviews#list-comments-for-a-pull-request-review) |
| `list_commits` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/commits` | [List commits on a pull request](https://docs.github.com/rest/pulls/pulls#list-commits-on-a-pull-request) |
| `list_files` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/files` | [List pull requests files](https://docs.github.com/rest/pulls/pulls#list-pull-requests-files) |
| `list_requested_reviewers` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers` | [Get all requested reviewers for a pull request](https://docs.github.com/rest/pulls/review-requests#get-all-requested-reviewers-for-a-pull-request) |
| `list_review_comments` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/comments` | [List review comments on a pull request](https://docs.github.com/rest/pulls/comments#list-review-comments-on-a-pull-request) |
| `list_review_comments_for_repo` | `GET /repos/{owner}/{repo}/pulls/comments` | [List review comments in a repository](https://docs.github.com/rest/pulls/comments#list-review-comments-in-a-repository) |
| `list_reviews` | `GET /repos/{owner}/{repo}/pulls/{pull_number}/reviews` | [List reviews for a pull request](https://docs.github.com/rest/pulls/reviews#list-reviews-for-a-pull-request) |
| `merge` | `PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge` | [Merge a pull request](https://docs.github.com/rest/pulls/pulls#merge-a-pull-request) |
| `merge_async` | `PUT /repos/{owner}/{repo}/pulls/{pull_number}/merge-async` | [Merge a pull request asynchronously](https://docs.github.com/rest/pulls/pulls#merge-a-pull-request-asynchronously) |
| `remove_requested_reviewers` | `DELETE /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers` | [Remove requested reviewers from a pull request](https://docs.github.com/rest/pulls/review-requests#remove-requested-reviewers-from-a-pull-request) |
| `request_copilot_code_review` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/copilot-code-review` | [Request a Copilot code review for a pull request](https://docs.github.com/rest/pulls/copilot-code-review#request-a-copilot-code-review-for-a-pull-request) |
| `request_reviewers` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers` | [Request reviewers for a pull request](https://docs.github.com/rest/pulls/review-requests#request-reviewers-for-a-pull-request) |
| `rerequest_reviewers` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/requested_reviewers/rerequest` | [Rerequest reviewers for a pull request](https://docs.github.com/rest/pulls/review-requests#rerequest-reviewers-for-a-pull-request) |
| `submit_review` | `POST /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}/events` | [Submit a review for a pull request](https://docs.github.com/rest/pulls/reviews#submit-a-review-for-a-pull-request) |
| `update` | `PATCH /repos/{owner}/{repo}/pulls/{pull_number}` | [Update a pull request](https://docs.github.com/rest/pulls/pulls#update-a-pull-request) |
| `update_branch` | `PUT /repos/{owner}/{repo}/pulls/{pull_number}/update-branch` | [Update a pull request branch](https://docs.github.com/rest/pulls/pulls#update-a-pull-request-branch) |
| `update_review` | `PUT /repos/{owner}/{repo}/pulls/{pull_number}/reviews/{review_id}` | [Update a review for a pull request](https://docs.github.com/rest/pulls/reviews#update-a-review-for-a-pull-request) |
| `update_review_comment` | `PATCH /repos/{owner}/{repo}/pulls/comments/{comment_id}` | [Update a review comment for a pull request](https://docs.github.com/rest/pulls/comments#update-a-review-comment-for-a-pull-request) |

## rate_limit

| Method | HTTP | Summary |
| --- | --- | --- |
| `get` | `GET /rate_limit` | [Get rate limit status for the authenticated user](https://docs.github.com/rest/rate-limit/rate-limit#get-rate-limit-status-for-the-authenticated-user) |

## reactions

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_for_commit_comment` | `POST /repos/{owner}/{repo}/comments/{comment_id}/reactions` | [Create reaction for a commit comment](https://docs.github.com/rest/reactions/reactions#create-reaction-for-a-commit-comment) |
| `create_for_issue` | `POST /repos/{owner}/{repo}/issues/{issue_number}/reactions` | [Create reaction for an issue](https://docs.github.com/rest/reactions/reactions#create-reaction-for-an-issue) |
| `create_for_issue_comment` | `POST /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions` | [Create reaction for an issue comment](https://docs.github.com/rest/reactions/reactions#create-reaction-for-an-issue-comment) |
| `create_for_pull_request_review_comment` | `POST /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions` | [Create reaction for a pull request review comment](https://docs.github.com/rest/reactions/reactions#create-reaction-for-a-pull-request-review-comment) |
| `create_for_release` | `POST /repos/{owner}/{repo}/releases/{release_id}/reactions` | [Create reaction for a release](https://docs.github.com/rest/reactions/reactions#create-reaction-for-a-release) |
| `delete_for_commit_comment` | `DELETE /repos/{owner}/{repo}/comments/{comment_id}/reactions/{reaction_id}` | [Delete a commit comment reaction](https://docs.github.com/rest/reactions/reactions#delete-a-commit-comment-reaction) |
| `delete_for_issue` | `DELETE /repos/{owner}/{repo}/issues/{issue_number}/reactions/{reaction_id}` | [Delete an issue reaction](https://docs.github.com/rest/reactions/reactions#delete-an-issue-reaction) |
| `delete_for_issue_comment` | `DELETE /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions/{reaction_id}` | [Delete an issue comment reaction](https://docs.github.com/rest/reactions/reactions#delete-an-issue-comment-reaction) |
| `delete_for_pull_request_comment` | `DELETE /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions/{reaction_id}` | [Delete a pull request comment reaction](https://docs.github.com/rest/reactions/reactions#delete-a-pull-request-comment-reaction) |
| `delete_for_release` | `DELETE /repos/{owner}/{repo}/releases/{release_id}/reactions/{reaction_id}` | [Delete a release reaction](https://docs.github.com/rest/reactions/reactions#delete-a-release-reaction) |
| `list_for_commit_comment` | `GET /repos/{owner}/{repo}/comments/{comment_id}/reactions` | [List reactions for a commit comment](https://docs.github.com/rest/reactions/reactions#list-reactions-for-a-commit-comment) |
| `list_for_issue` | `GET /repos/{owner}/{repo}/issues/{issue_number}/reactions` | [List reactions for an issue](https://docs.github.com/rest/reactions/reactions#list-reactions-for-an-issue) |
| `list_for_issue_comment` | `GET /repos/{owner}/{repo}/issues/comments/{comment_id}/reactions` | [List reactions for an issue comment](https://docs.github.com/rest/reactions/reactions#list-reactions-for-an-issue-comment) |
| `list_for_pull_request_review_comment` | `GET /repos/{owner}/{repo}/pulls/comments/{comment_id}/reactions` | [List reactions for a pull request review comment](https://docs.github.com/rest/reactions/reactions#list-reactions-for-a-pull-request-review-comment) |
| `list_for_release` | `GET /repos/{owner}/{repo}/releases/{release_id}/reactions` | [List reactions for a release](https://docs.github.com/rest/reactions/reactions#list-reactions-for-a-release) |

## repos

| Method | HTTP | Summary |
| --- | --- | --- |
| `accept_invitation_for_authenticated_user` | `PATCH /user/repository_invitations/{invitation_id}` | [Accept a repository invitation](https://docs.github.com/rest/collaborators/invitations#accept-a-repository-invitation) |
| `add_app_access_restrictions` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps` | [Add app access restrictions](https://docs.github.com/rest/branches/branch-protection#add-app-access-restrictions) |
| `add_collaborator` | `PUT /repos/{owner}/{repo}/collaborators/{username}` | [Add a repository collaborator](https://docs.github.com/rest/collaborators/collaborators#add-a-repository-collaborator) |
| `add_status_check_contexts` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts` | [Add status check contexts](https://docs.github.com/rest/branches/branch-protection#add-status-check-contexts) |
| `add_team_access_restrictions` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams` | [Add team access restrictions](https://docs.github.com/rest/branches/branch-protection#add-team-access-restrictions) |
| `add_user_access_restrictions` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users` | [Add user access restrictions](https://docs.github.com/rest/branches/branch-protection#add-user-access-restrictions) |
| `cancel_pages_deployment` | `POST /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}/cancel` | [Cancel a GitHub Pages deployment](https://docs.github.com/rest/pages/pages#cancel-a-github-pages-deployment) |
| `check_automated_security_fixes` | `GET /repos/{owner}/{repo}/automated-security-fixes` | [Check if Dependabot security updates are enabled for a repository](https://docs.github.com/rest/repos/repos#check-if-dependabot-security-updates-are-enabled-for-a-repository) |
| `check_collaborator` | `GET /repos/{owner}/{repo}/collaborators/{username}` | [Check if a user is a repository collaborator](https://docs.github.com/rest/collaborators/collaborators#check-if-a-user-is-a-repository-collaborator) |
| `check_immutable_releases` | `GET /repos/{owner}/{repo}/immutable-releases` | [Check if immutable releases are enabled for a repository](https://docs.github.com/rest/repos/repos#check-if-immutable-releases-are-enabled-for-a-repository) |
| `check_private_vulnerability_reporting` | `GET /repos/{owner}/{repo}/private-vulnerability-reporting` | [Check if private vulnerability reporting is enabled for a repository](https://docs.github.com/rest/repos/repos#check-if-private-vulnerability-reporting-is-enabled-for-a-repository) |
| `check_vulnerability_alerts` | `GET /repos/{owner}/{repo}/vulnerability-alerts` | [Check if vulnerability alerts are enabled for a repository](https://docs.github.com/rest/repos/repos#check-if-vulnerability-alerts-are-enabled-for-a-repository) |
| `codeowners_errors` | `GET /repos/{owner}/{repo}/codeowners/errors` | [List CODEOWNERS errors](https://docs.github.com/rest/repos/repos#list-codeowners-errors) |
| `compare_commits` | `GET /repos/{owner}/{repo}/compare/{basehead}` | [Compare two commits](https://docs.github.com/rest/commits/commits#compare-two-commits) |
| `create_attestation` | `POST /repos/{owner}/{repo}/attestations` | [Create an attestation](https://docs.github.com/rest/repos/attestations#create-an-attestation) |
| `create_autolink` | `POST /repos/{owner}/{repo}/autolinks` | [Create an autolink reference for a repository](https://docs.github.com/rest/repos/autolinks#create-an-autolink-reference-for-a-repository) |
| `create_commit_comment` | `POST /repos/{owner}/{repo}/commits/{commit_sha}/comments` | [Create a commit comment](https://docs.github.com/rest/commits/comments#create-a-commit-comment) |
| `create_commit_signature_protection` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures` | [Create commit signature protection](https://docs.github.com/rest/branches/branch-protection#create-commit-signature-protection) |
| `create_commit_status` | `POST /repos/{owner}/{repo}/statuses/{sha}` | [Create a commit status](https://docs.github.com/rest/commits/statuses#create-a-commit-status) |
| `create_deploy_key` | `POST /repos/{owner}/{repo}/keys` | [Create a deploy key](https://docs.github.com/rest/deploy-keys/deploy-keys#create-a-deploy-key) |
| `create_deployment` | `POST /repos/{owner}/{repo}/deployments` | [Create a deployment](https://docs.github.com/rest/deployments/deployments#create-a-deployment) |
| `create_deployment_branch_policy` | `POST /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies` | [Create a deployment branch policy](https://docs.github.com/rest/deployments/branch-policies#create-a-deployment-branch-policy) |
| `create_deployment_protection_rule` | `POST /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules` | [Create a custom deployment protection rule on an environment](https://docs.github.com/rest/deployments/protection-rules#create-a-custom-deployment-protection-rule-on-an-environment) |
| `create_deployment_status` | `POST /repos/{owner}/{repo}/deployments/{deployment_id}/statuses` | [Create a deployment status](https://docs.github.com/rest/deployments/statuses#create-a-deployment-status) |
| `create_dispatch_event` | `POST /repos/{owner}/{repo}/dispatches` | [Create a repository dispatch event](https://docs.github.com/rest/repos/repos#create-a-repository-dispatch-event) |
| `create_enterprise_ruleset` | `POST /enterprises/{enterprise}/rulesets` | [Create an enterprise repository ruleset](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#create-an-enterprise-repository-ruleset) |
| `create_for_authenticated_user` | `POST /user/repos` | [Create a repository for the authenticated user](https://docs.github.com/rest/repos/repos#create-a-repository-for-the-authenticated-user) |
| `create_fork` | `POST /repos/{owner}/{repo}/forks` | [Create a fork](https://docs.github.com/rest/repos/forks#create-a-fork) |
| `create_in_org` | `POST /orgs/{org}/repos` | [Create an organization repository](https://docs.github.com/rest/repos/repos#create-an-organization-repository) |
| `create_or_update_environment` | `PUT /repos/{owner}/{repo}/environments/{environment_name}` | [Create or update an environment](https://docs.github.com/rest/deployments/environments#create-or-update-an-environment) |
| `create_or_update_file_contents` | `PUT /repos/{owner}/{repo}/contents/{path}` | [Create or update file contents](https://docs.github.com/rest/repos/contents#create-or-update-file-contents) |
| `create_org_ruleset` | `POST /orgs/{org}/rulesets` | [Create an organization repository ruleset](https://docs.github.com/rest/orgs/rules#create-an-organization-repository-ruleset) |
| `create_pages_deployment` | `POST /repos/{owner}/{repo}/pages/deployments` | [Create a GitHub Pages deployment](https://docs.github.com/rest/pages/pages#create-a-github-pages-deployment) |
| `create_pages_site` | `POST /repos/{owner}/{repo}/pages` | [Create a GitHub Enterprise Cloud Pages site](https://docs.github.com/rest/pages/pages#create-a-apiname-pages-site) |
| `create_release` | `POST /repos/{owner}/{repo}/releases` | [Create a release](https://docs.github.com/rest/releases/releases#create-a-release) |
| `create_repo_ruleset` | `POST /repos/{owner}/{repo}/rulesets` | [Create a repository ruleset](https://docs.github.com/rest/repos/rules#create-a-repository-ruleset) |
| `create_using_template` | `POST /repos/{template_owner}/{template_repo}/generate` | [Create a repository using a template](https://docs.github.com/rest/repos/repos#create-a-repository-using-a-template) |
| `create_webhook` | `POST /repos/{owner}/{repo}/hooks` | [Create a repository webhook](https://docs.github.com/rest/repos/webhooks#create-a-repository-webhook) |
| `custom_properties_for_repos_create_or_update_repository_values` | `PATCH /repos/{owner}/{repo}/properties/values` | [Create or update custom property values for a repository](https://docs.github.com/rest/repos/custom-properties#create-or-update-custom-property-values-for-a-repository) |
| `custom_properties_for_repos_get_repository_values` | `GET /repos/{owner}/{repo}/properties/values` | [Get all custom property values for a repository](https://docs.github.com/rest/repos/custom-properties#get-all-custom-property-values-for-a-repository) |
| `decline_invitation_for_authenticated_user` | `DELETE /user/repository_invitations/{invitation_id}` | [Decline a repository invitation](https://docs.github.com/rest/collaborators/invitations#decline-a-repository-invitation) |
| `delete` | `DELETE /repos/{owner}/{repo}` | [Delete a repository](https://docs.github.com/rest/repos/repos#delete-a-repository) |
| `delete_access_restrictions` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions` | [Delete access restrictions](https://docs.github.com/rest/branches/branch-protection#delete-access-restrictions) |
| `delete_admin_branch_protection` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins` | [Delete admin branch protection](https://docs.github.com/rest/branches/branch-protection#delete-admin-branch-protection) |
| `delete_an_environment` | `DELETE /repos/{owner}/{repo}/environments/{environment_name}` | [Delete an environment](https://docs.github.com/rest/deployments/environments#delete-an-environment) |
| `delete_autolink` | `DELETE /repos/{owner}/{repo}/autolinks/{autolink_id}` | [Delete an autolink reference from a repository](https://docs.github.com/rest/repos/autolinks#delete-an-autolink-reference-from-a-repository) |
| `delete_branch_protection` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection` | [Delete branch protection](https://docs.github.com/rest/branches/branch-protection#delete-branch-protection) |
| `delete_commit_comment` | `DELETE /repos/{owner}/{repo}/comments/{comment_id}` | [Delete a commit comment](https://docs.github.com/rest/commits/comments#delete-a-commit-comment) |
| `delete_commit_signature_protection` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures` | [Delete commit signature protection](https://docs.github.com/rest/branches/branch-protection#delete-commit-signature-protection) |
| `delete_deploy_key` | `DELETE /repos/{owner}/{repo}/keys/{key_id}` | [Delete a deploy key](https://docs.github.com/rest/deploy-keys/deploy-keys#delete-a-deploy-key) |
| `delete_deployment` | `DELETE /repos/{owner}/{repo}/deployments/{deployment_id}` | [Delete a deployment](https://docs.github.com/rest/deployments/deployments#delete-a-deployment) |
| `delete_deployment_branch_policy` | `DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}` | [Delete a deployment branch policy](https://docs.github.com/rest/deployments/branch-policies#delete-a-deployment-branch-policy) |
| `delete_enterprise_ruleset` | `DELETE /enterprises/{enterprise}/rulesets/{ruleset_id}` | [Delete an enterprise repository ruleset](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#delete-an-enterprise-repository-ruleset) |
| `delete_file` | `DELETE /repos/{owner}/{repo}/contents/{path}` | [Delete a file](https://docs.github.com/rest/repos/contents#delete-a-file) |
| `delete_invitation` | `DELETE /repos/{owner}/{repo}/invitations/{invitation_id}` | [Delete a repository invitation](https://docs.github.com/rest/collaborators/invitations#delete-a-repository-invitation) |
| `delete_org_ruleset` | `DELETE /orgs/{org}/rulesets/{ruleset_id}` | [Delete an organization repository ruleset](https://docs.github.com/rest/orgs/rules#delete-an-organization-repository-ruleset) |
| `delete_pages_site` | `DELETE /repos/{owner}/{repo}/pages` | [Delete a GitHub Enterprise Cloud Pages site](https://docs.github.com/rest/pages/pages#delete-a-apiname-pages-site) |
| `delete_pull_request_review_protection` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews` | [Delete pull request review protection](https://docs.github.com/rest/branches/branch-protection#delete-pull-request-review-protection) |
| `delete_release` | `DELETE /repos/{owner}/{repo}/releases/{release_id}` | [Delete a release](https://docs.github.com/rest/releases/releases#delete-a-release) |
| `delete_release_asset` | `DELETE /repos/{owner}/{repo}/releases/assets/{asset_id}` | [Delete a release asset](https://docs.github.com/rest/releases/assets#delete-a-release-asset) |
| `delete_repo_ruleset` | `DELETE /repos/{owner}/{repo}/rulesets/{ruleset_id}` | [Delete a repository ruleset](https://docs.github.com/rest/repos/rules#delete-a-repository-ruleset) |
| `delete_webhook` | `DELETE /repos/{owner}/{repo}/hooks/{hook_id}` | [Delete a repository webhook](https://docs.github.com/rest/repos/webhooks#delete-a-repository-webhook) |
| `disable_automated_security_fixes` | `DELETE /repos/{owner}/{repo}/automated-security-fixes` | [Disable Dependabot security updates](https://docs.github.com/rest/repos/repos#disable-dependabot-security-updates) |
| `disable_deployment_protection_rule` | `DELETE /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}` | [Disable a custom protection rule for an environment](https://docs.github.com/rest/deployments/protection-rules#disable-a-custom-protection-rule-for-an-environment) |
| `disable_immutable_releases` | `DELETE /repos/{owner}/{repo}/immutable-releases` | [Disable immutable releases](https://docs.github.com/rest/repos/repos#disable-immutable-releases) |
| `disable_lfs_for_repo` | `DELETE /repos/{owner}/{repo}/lfs` | [Disable Git LFS for a repository](https://docs.github.com/enterprise-cloud@latest/rest/repos/lfs#disable-git-lfs-for-a-repository) |
| `disable_private_vulnerability_reporting` | `DELETE /repos/{owner}/{repo}/private-vulnerability-reporting` | [Disable private vulnerability reporting for a repository](https://docs.github.com/rest/repos/repos#disable-private-vulnerability-reporting-for-a-repository) |
| `disable_vulnerability_alerts` | `DELETE /repos/{owner}/{repo}/vulnerability-alerts` | [Disable vulnerability alerts](https://docs.github.com/rest/repos/repos#disable-vulnerability-alerts) |
| `download_tarball_archive` | `GET /repos/{owner}/{repo}/tarball/{ref}` | [Download a repository archive (tar)](https://docs.github.com/rest/repos/contents#download-a-repository-archive-tar) |
| `download_zipball_archive` | `GET /repos/{owner}/{repo}/zipball/{ref}` | [Download a repository archive (zip)](https://docs.github.com/rest/repos/contents#download-a-repository-archive-zip) |
| `enable_automated_security_fixes` | `PUT /repos/{owner}/{repo}/automated-security-fixes` | [Enable Dependabot security updates](https://docs.github.com/rest/repos/repos#enable-dependabot-security-updates) |
| `enable_immutable_releases` | `PUT /repos/{owner}/{repo}/immutable-releases` | [Enable immutable releases](https://docs.github.com/rest/repos/repos#enable-immutable-releases) |
| `enable_lfs_for_repo` | `PUT /repos/{owner}/{repo}/lfs` | [Enable Git LFS for a repository](https://docs.github.com/enterprise-cloud@latest/rest/repos/lfs#enable-git-lfs-for-a-repository) |
| `enable_private_vulnerability_reporting` | `PUT /repos/{owner}/{repo}/private-vulnerability-reporting` | [Enable private vulnerability reporting for a repository](https://docs.github.com/rest/repos/repos#enable-private-vulnerability-reporting-for-a-repository) |
| `enable_vulnerability_alerts` | `PUT /repos/{owner}/{repo}/vulnerability-alerts` | [Enable vulnerability alerts](https://docs.github.com/rest/repos/repos#enable-vulnerability-alerts) |
| `generate_release_notes` | `POST /repos/{owner}/{repo}/releases/generate-notes` | [Generate release notes content for a release](https://docs.github.com/rest/releases/releases#generate-release-notes-content-for-a-release) |
| `get` | `GET /repos/{owner}/{repo}` | [Get a repository](https://docs.github.com/rest/repos/repos#get-a-repository) |
| `get_access_restrictions` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions` | [Get access restrictions](https://docs.github.com/rest/branches/branch-protection#get-access-restrictions) |
| `get_admin_branch_protection` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins` | [Get admin branch protection](https://docs.github.com/rest/branches/branch-protection#get-admin-branch-protection) |
| `get_all_deployment_protection_rules` | `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules` | [Get all deployment protection rules for an environment](https://docs.github.com/rest/deployments/protection-rules#get-all-deployment-protection-rules-for-an-environment) |
| `get_all_environments` | `GET /repos/{owner}/{repo}/environments` | [List environments](https://docs.github.com/rest/deployments/environments#list-environments) |
| `get_all_status_check_contexts` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts` | [Get all status check contexts](https://docs.github.com/rest/branches/branch-protection#get-all-status-check-contexts) |
| `get_all_topics` | `GET /repos/{owner}/{repo}/topics` | [Get all repository topics](https://docs.github.com/rest/repos/repos#get-all-repository-topics) |
| `get_apps_with_access_to_protected_branch` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps` | [Get apps with access to the protected branch](https://docs.github.com/rest/branches/branch-protection#get-apps-with-access-to-the-protected-branch) |
| `get_autolink` | `GET /repos/{owner}/{repo}/autolinks/{autolink_id}` | [Get an autolink reference of a repository](https://docs.github.com/rest/repos/autolinks#get-an-autolink-reference-of-a-repository) |
| `get_branch` | `GET /repos/{owner}/{repo}/branches/{branch}` | [Get a branch](https://docs.github.com/rest/branches/branches#get-a-branch) |
| `get_branch_protection` | `GET /repos/{owner}/{repo}/branches/{branch}/protection` | [Get branch protection](https://docs.github.com/rest/branches/branch-protection#get-branch-protection) |
| `get_branch_rules` | `GET /repos/{owner}/{repo}/rules/branches/{branch}` | [Get rules for a branch](https://docs.github.com/rest/repos/rules#get-rules-for-a-branch) |
| `get_clones` | `GET /repos/{owner}/{repo}/traffic/clones` | [Get repository clones](https://docs.github.com/rest/metrics/traffic#get-repository-clones) |
| `get_code_frequency_stats` | `GET /repos/{owner}/{repo}/stats/code_frequency` | [Get the weekly commit activity](https://docs.github.com/rest/metrics/statistics#get-the-weekly-commit-activity) |
| `get_collaborator_permission_level` | `GET /repos/{owner}/{repo}/collaborators/{username}/permission` | [Get repository permissions for a user](https://docs.github.com/rest/collaborators/collaborators#get-repository-permissions-for-a-user) |
| `get_combined_status_for_ref` | `GET /repos/{owner}/{repo}/commits/{ref}/status` | [Get the combined status for a specific reference](https://docs.github.com/rest/commits/statuses#get-the-combined-status-for-a-specific-reference) |
| `get_commit` | `GET /repos/{owner}/{repo}/commits/{ref}` | [Get a commit](https://docs.github.com/rest/commits/commits#get-a-commit) |
| `get_commit_activity_stats` | `GET /repos/{owner}/{repo}/stats/commit_activity` | [Get the last year of commit activity](https://docs.github.com/rest/metrics/statistics#get-the-last-year-of-commit-activity) |
| `get_commit_comment` | `GET /repos/{owner}/{repo}/comments/{comment_id}` | [Get a commit comment](https://docs.github.com/rest/commits/comments#get-a-commit-comment) |
| `get_commit_signature_protection` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_signatures` | [Get commit signature protection](https://docs.github.com/rest/branches/branch-protection#get-commit-signature-protection) |
| `get_community_profile_metrics` | `GET /repos/{owner}/{repo}/community/profile` | [Get community profile metrics](https://docs.github.com/rest/metrics/community#get-community-profile-metrics) |
| `get_content` | `GET /repos/{owner}/{repo}/contents/{path}` | [Get repository content](https://docs.github.com/rest/repos/contents#get-repository-content) |
| `get_contributors_stats` | `GET /repos/{owner}/{repo}/stats/contributors` | [Get all contributor commit activity](https://docs.github.com/rest/metrics/statistics#get-all-contributor-commit-activity) |
| `get_custom_deployment_protection_rule` | `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/{protection_rule_id}` | [Get a custom deployment protection rule](https://docs.github.com/rest/deployments/protection-rules#get-a-custom-deployment-protection-rule) |
| `get_deploy_key` | `GET /repos/{owner}/{repo}/keys/{key_id}` | [Get a deploy key](https://docs.github.com/rest/deploy-keys/deploy-keys#get-a-deploy-key) |
| `get_deployment` | `GET /repos/{owner}/{repo}/deployments/{deployment_id}` | [Get a deployment](https://docs.github.com/rest/deployments/deployments#get-a-deployment) |
| `get_deployment_branch_policy` | `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}` | [Get a deployment branch policy](https://docs.github.com/rest/deployments/branch-policies#get-a-deployment-branch-policy) |
| `get_deployment_status` | `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses/{status_id}` | [Get a deployment status](https://docs.github.com/rest/deployments/statuses#get-a-deployment-status) |
| `get_enterprise_ruleset` | `GET /enterprises/{enterprise}/rulesets/{ruleset_id}` | [Get an enterprise repository ruleset](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#get-an-enterprise-repository-ruleset) |
| `get_environment` | `GET /repos/{owner}/{repo}/environments/{environment_name}` | [Get an environment](https://docs.github.com/rest/deployments/environments#get-an-environment) |
| `get_hash_algorithm` | `GET /repos/{owner}/{repo}/hash-algorithm` | [Get the hash algorithm for a repository](https://docs.github.com/rest/repos/repos#get-the-hash-algorithm-for-a-repository) |
| `get_latest_pages_build` | `GET /repos/{owner}/{repo}/pages/builds/latest` | [Get latest Pages build](https://docs.github.com/rest/pages/pages#get-latest-pages-build) |
| `get_latest_release` | `GET /repos/{owner}/{repo}/releases/latest` | [Get the latest release](https://docs.github.com/rest/releases/releases#get-the-latest-release) |
| `get_org_rule_suite` | `GET /orgs/{org}/rulesets/rule-suites/{rule_suite_id}` | [Get an organization rule suite](https://docs.github.com/rest/orgs/rule-suites#get-an-organization-rule-suite) |
| `get_org_rule_suites` | `GET /orgs/{org}/rulesets/rule-suites` | [List organization rule suites](https://docs.github.com/rest/orgs/rule-suites#list-organization-rule-suites) |
| `get_org_ruleset` | `GET /orgs/{org}/rulesets/{ruleset_id}` | [Get an organization repository ruleset](https://docs.github.com/rest/orgs/rules#get-an-organization-repository-ruleset) |
| `get_org_rulesets` | `GET /orgs/{org}/rulesets` | [Get all organization repository rulesets](https://docs.github.com/rest/orgs/rules#get-all-organization-repository-rulesets) |
| `get_pages` | `GET /repos/{owner}/{repo}/pages` | [Get a GitHub Enterprise Cloud Pages site](https://docs.github.com/rest/pages/pages#get-a-apiname-pages-site) |
| `get_pages_build` | `GET /repos/{owner}/{repo}/pages/builds/{build_id}` | [Get GitHub Enterprise Cloud Pages build](https://docs.github.com/rest/pages/pages#get-apiname-pages-build) |
| `get_pages_deployment` | `GET /repos/{owner}/{repo}/pages/deployments/{pages_deployment_id}` | [Get the status of a GitHub Pages deployment](https://docs.github.com/rest/pages/pages#get-the-status-of-a-github-pages-deployment) |
| `get_pages_health_check` | `GET /repos/{owner}/{repo}/pages/health` | [Get a DNS health check for GitHub Pages](https://docs.github.com/rest/pages/pages#get-a-dns-health-check-for-github-pages) |
| `get_participation_stats` | `GET /repos/{owner}/{repo}/stats/participation` | [Get the weekly commit count](https://docs.github.com/rest/metrics/statistics#get-the-weekly-commit-count) |
| `get_pull_request_review_protection` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews` | [Get pull request review protection](https://docs.github.com/rest/branches/branch-protection#get-pull-request-review-protection) |
| `get_punch_card_stats` | `GET /repos/{owner}/{repo}/stats/punch_card` | [Get the hourly commit count for each day](https://docs.github.com/rest/metrics/statistics#get-the-hourly-commit-count-for-each-day) |
| `get_readme` | `GET /repos/{owner}/{repo}/readme` | [Get a repository README](https://docs.github.com/rest/repos/contents#get-a-repository-readme) |
| `get_readme_in_directory` | `GET /repos/{owner}/{repo}/readme/{dir}` | [Get a repository README for a directory](https://docs.github.com/rest/repos/contents#get-a-repository-readme-for-a-directory) |
| `get_release` | `GET /repos/{owner}/{repo}/releases/{release_id}` | [Get a release](https://docs.github.com/rest/releases/releases#get-a-release) |
| `get_release_asset` | `GET /repos/{owner}/{repo}/releases/assets/{asset_id}` | [Get a release asset](https://docs.github.com/rest/releases/assets#get-a-release-asset) |
| `get_release_by_tag` | `GET /repos/{owner}/{repo}/releases/tags/{tag}` | [Get a release by tag name](https://docs.github.com/rest/releases/releases#get-a-release-by-tag-name) |
| `get_repo_push_bypass_request` | `GET /repos/{owner}/{repo}/bypass-requests/push-rules/{bypass_request_number}` | [Get a repository push bypass request](https://docs.github.com/enterprise-cloud@latest/rest/repos/bypass-requests#get-a-repository-push-bypass-request) |
| `get_repo_rule_suite` | `GET /repos/{owner}/{repo}/rulesets/rule-suites/{rule_suite_id}` | [Get a repository rule suite](https://docs.github.com/rest/repos/rule-suites#get-a-repository-rule-suite) |
| `get_repo_rule_suites` | `GET /repos/{owner}/{repo}/rulesets/rule-suites` | [List repository rule suites](https://docs.github.com/rest/repos/rule-suites#list-repository-rule-suites) |
| `get_repo_ruleset` | `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}` | [Get a repository ruleset](https://docs.github.com/rest/repos/rules#get-a-repository-ruleset) |
| `get_repo_ruleset_history` | `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history` | [Get repository ruleset history](https://docs.github.com/rest/repos/rules#get-repository-ruleset-history) |
| `get_repo_ruleset_version` | `GET /repos/{owner}/{repo}/rulesets/{ruleset_id}/history/{version_id}` | [Get repository ruleset version](https://docs.github.com/rest/repos/rules#get-repository-ruleset-version) |
| `get_repo_rulesets` | `GET /repos/{owner}/{repo}/rulesets` | [Get all repository rulesets](https://docs.github.com/rest/repos/rules#get-all-repository-rulesets) |
| `get_status_checks_protection` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks` | [Get status checks protection](https://docs.github.com/rest/branches/branch-protection#get-status-checks-protection) |
| `get_teams_with_access_to_protected_branch` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams` | [Get teams with access to the protected branch](https://docs.github.com/rest/branches/branch-protection#get-teams-with-access-to-the-protected-branch) |
| `get_top_paths` | `GET /repos/{owner}/{repo}/traffic/popular/paths` | [Get top referral paths](https://docs.github.com/rest/metrics/traffic#get-top-referral-paths) |
| `get_top_referrers` | `GET /repos/{owner}/{repo}/traffic/popular/referrers` | [Get top referral sources](https://docs.github.com/rest/metrics/traffic#get-top-referral-sources) |
| `get_users_with_access_to_protected_branch` | `GET /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users` | [Get users with access to the protected branch](https://docs.github.com/rest/branches/branch-protection#get-users-with-access-to-the-protected-branch) |
| `get_views` | `GET /repos/{owner}/{repo}/traffic/views` | [Get page views](https://docs.github.com/rest/metrics/traffic#get-page-views) |
| `get_webhook` | `GET /repos/{owner}/{repo}/hooks/{hook_id}` | [Get a repository webhook](https://docs.github.com/rest/repos/webhooks#get-a-repository-webhook) |
| `get_webhook_config_for_repo` | `GET /repos/{owner}/{repo}/hooks/{hook_id}/config` | [Get a webhook configuration for a repository](https://docs.github.com/rest/repos/webhooks#get-a-webhook-configuration-for-a-repository) |
| `get_webhook_delivery` | `GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}` | [Get a delivery for a repository webhook](https://docs.github.com/rest/repos/webhooks#get-a-delivery-for-a-repository-webhook) |
| `list_activities` | `GET /repos/{owner}/{repo}/activity` | [List repository activities](https://docs.github.com/rest/repos/repos#list-repository-activities) |
| `list_attestations` | `GET /repos/{owner}/{repo}/attestations/{subject_digest}` | [List attestations](https://docs.github.com/rest/repos/attestations#list-attestations) |
| `list_autolinks` | `GET /repos/{owner}/{repo}/autolinks` | [Get all autolinks of a repository](https://docs.github.com/rest/repos/autolinks#get-all-autolinks-of-a-repository) |
| `list_branches` | `GET /repos/{owner}/{repo}/branches` | [List branches](https://docs.github.com/rest/branches/branches#list-branches) |
| `list_branches_for_head_commit` | `GET /repos/{owner}/{repo}/commits/{commit_sha}/branches-where-head` | [List branches for HEAD commit](https://docs.github.com/rest/commits/commits#list-branches-for-head-commit) |
| `list_collaborators` | `GET /repos/{owner}/{repo}/collaborators` | [List repository collaborators](https://docs.github.com/rest/collaborators/collaborators#list-repository-collaborators) |
| `list_comments_for_commit` | `GET /repos/{owner}/{repo}/commits/{commit_sha}/comments` | [List commit comments](https://docs.github.com/rest/commits/comments#list-commit-comments) |
| `list_commit_comments_for_repo` | `GET /repos/{owner}/{repo}/comments` | [List commit comments for a repository](https://docs.github.com/rest/commits/comments#list-commit-comments-for-a-repository) |
| `list_commit_statuses_for_ref` | `GET /repos/{owner}/{repo}/commits/{ref}/statuses` | [List commit statuses for a reference](https://docs.github.com/rest/commits/statuses#list-commit-statuses-for-a-reference) |
| `list_commits` | `GET /repos/{owner}/{repo}/commits` | [List commits](https://docs.github.com/rest/commits/commits#list-commits) |
| `list_contributors` | `GET /repos/{owner}/{repo}/contributors` | [List repository contributors](https://docs.github.com/rest/repos/repos#list-repository-contributors) |
| `list_custom_deployment_rule_integrations` | `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment_protection_rules/apps` | [List custom deployment rule integrations available for an environment](https://docs.github.com/rest/deployments/protection-rules#list-custom-deployment-rule-integrations-available-for-an-environment) |
| `list_deploy_keys` | `GET /repos/{owner}/{repo}/keys` | [List deploy keys](https://docs.github.com/rest/deploy-keys/deploy-keys#list-deploy-keys) |
| `list_deployment_branch_policies` | `GET /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies` | [List deployment branch policies](https://docs.github.com/rest/deployments/branch-policies#list-deployment-branch-policies) |
| `list_deployment_statuses` | `GET /repos/{owner}/{repo}/deployments/{deployment_id}/statuses` | [List deployment statuses](https://docs.github.com/rest/deployments/statuses#list-deployment-statuses) |
| `list_deployments` | `GET /repos/{owner}/{repo}/deployments` | [List deployments](https://docs.github.com/rest/deployments/deployments#list-deployments) |
| `list_for_authenticated_user` | `GET /user/repos` | [List repositories for the authenticated user](https://docs.github.com/rest/repos/repos#list-repositories-for-the-authenticated-user) |
| `list_for_org` | `GET /orgs/{org}/repos` | [List organization repositories](https://docs.github.com/rest/repos/repos#list-organization-repositories) |
| `list_for_user` | `GET /users/{username}/repos` | [List repositories for a user](https://docs.github.com/rest/repos/repos#list-repositories-for-a-user) |
| `list_forks` | `GET /repos/{owner}/{repo}/forks` | [List forks](https://docs.github.com/rest/repos/forks#list-forks) |
| `list_invitations` | `GET /repos/{owner}/{repo}/invitations` | [List repository invitations](https://docs.github.com/rest/collaborators/invitations#list-repository-invitations) |
| `list_invitations_for_authenticated_user` | `GET /user/repository_invitations` | [List repository invitations for the authenticated user](https://docs.github.com/rest/collaborators/invitations#list-repository-invitations-for-the-authenticated-user) |
| `list_issue_types` | `GET /repos/{owner}/{repo}/issue-types` | [List issue types for a repository](https://docs.github.com/rest/repos/issue-types#list-issue-types-for-a-repository) |
| `list_languages` | `GET /repos/{owner}/{repo}/languages` | [List repository languages](https://docs.github.com/rest/repos/repos#list-repository-languages) |
| `list_pages_builds` | `GET /repos/{owner}/{repo}/pages/builds` | [List GitHub Enterprise Cloud Pages builds](https://docs.github.com/rest/pages/pages#list-apiname-pages-builds) |
| `list_planning_statuses` | `GET /repos/{owner}/{repo}/planning-statuses` | [List planning statuses for a repository](https://docs.github.com/rest/repos/planning-statuses#list-planning-statuses-for-a-repository) |
| `list_public` | `GET /repositories` | [List public repositories](https://docs.github.com/rest/repos/repos#list-public-repositories) |
| `list_pull_requests_associated_with_commit` | `GET /repos/{owner}/{repo}/commits/{commit_sha}/pulls` | [List pull requests associated with a commit](https://docs.github.com/rest/commits/commits#list-pull-requests-associated-with-a-commit) |
| `list_release_assets` | `GET /repos/{owner}/{repo}/releases/{release_id}/assets` | [List release assets](https://docs.github.com/rest/releases/assets#list-release-assets) |
| `list_releases` | `GET /repos/{owner}/{repo}/releases` | [List releases](https://docs.github.com/rest/releases/releases#list-releases) |
| `list_repo_push_bypass_requests` | `GET /repos/{owner}/{repo}/bypass-requests/push-rules` | [List repository push rule bypass requests](https://docs.github.com/enterprise-cloud@latest/rest/repos/bypass-requests#list-repository-push-rule-bypass-requests) |
| `list_tags` | `GET /repos/{owner}/{repo}/tags` | [List repository tags](https://docs.github.com/rest/repos/repos#list-repository-tags) |
| `list_teams` | `GET /repos/{owner}/{repo}/teams` | [List repository teams](https://docs.github.com/rest/repos/repos#list-repository-teams) |
| `list_webhook_deliveries` | `GET /repos/{owner}/{repo}/hooks/{hook_id}/deliveries` | [List deliveries for a repository webhook](https://docs.github.com/rest/repos/webhooks#list-deliveries-for-a-repository-webhook) |
| `list_webhooks` | `GET /repos/{owner}/{repo}/hooks` | [List repository webhooks](https://docs.github.com/rest/repos/webhooks#list-repository-webhooks) |
| `merge` | `POST /repos/{owner}/{repo}/merges` | [Merge a branch](https://docs.github.com/rest/branches/branches#merge-a-branch) |
| `merge_upstream` | `POST /repos/{owner}/{repo}/merge-upstream` | [Sync a fork branch with the upstream repository](https://docs.github.com/rest/branches/branches#sync-a-fork-branch-with-the-upstream-repository) |
| `ping_webhook` | `POST /repos/{owner}/{repo}/hooks/{hook_id}/pings` | [Ping a repository webhook](https://docs.github.com/rest/repos/webhooks#ping-a-repository-webhook) |
| `redeliver_webhook_delivery` | `POST /repos/{owner}/{repo}/hooks/{hook_id}/deliveries/{delivery_id}/attempts` | [Redeliver a delivery for a repository webhook](https://docs.github.com/rest/repos/webhooks#redeliver-a-delivery-for-a-repository-webhook) |
| `remove_app_access_restrictions` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps` | [Remove app access restrictions](https://docs.github.com/rest/branches/branch-protection#remove-app-access-restrictions) |
| `remove_collaborator` | `DELETE /repos/{owner}/{repo}/collaborators/{username}` | [Remove a repository collaborator](https://docs.github.com/rest/collaborators/collaborators#remove-a-repository-collaborator) |
| `remove_status_check_contexts` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts` | [Remove status check contexts](https://docs.github.com/rest/branches/branch-protection#remove-status-check-contexts) |
| `remove_status_check_protection` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks` | [Remove status check protection](https://docs.github.com/rest/branches/branch-protection#remove-status-check-protection) |
| `remove_team_access_restrictions` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams` | [Remove team access restrictions](https://docs.github.com/rest/branches/branch-protection#remove-team-access-restrictions) |
| `remove_user_access_restrictions` | `DELETE /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users` | [Remove user access restrictions](https://docs.github.com/rest/branches/branch-protection#remove-user-access-restrictions) |
| `rename_branch` | `POST /repos/{owner}/{repo}/branches/{branch}/rename` | [Rename a branch](https://docs.github.com/rest/branches/branches#rename-a-branch) |
| `replace_all_topics` | `PUT /repos/{owner}/{repo}/topics` | [Replace all repository topics](https://docs.github.com/rest/repos/repos#replace-all-repository-topics) |
| `request_pages_build` | `POST /repos/{owner}/{repo}/pages/builds` | [Request a GitHub Enterprise Cloud Pages build](https://docs.github.com/rest/pages/pages#request-a-apiname-pages-build) |
| `set_admin_branch_protection` | `POST /repos/{owner}/{repo}/branches/{branch}/protection/enforce_admins` | [Set admin branch protection](https://docs.github.com/rest/branches/branch-protection#set-admin-branch-protection) |
| `set_app_access_restrictions` | `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/apps` | [Set app access restrictions](https://docs.github.com/rest/branches/branch-protection#set-app-access-restrictions) |
| `set_status_check_contexts` | `PUT /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks/contexts` | [Set status check contexts](https://docs.github.com/rest/branches/branch-protection#set-status-check-contexts) |
| `set_team_access_restrictions` | `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/teams` | [Set team access restrictions](https://docs.github.com/rest/branches/branch-protection#set-team-access-restrictions) |
| `set_user_access_restrictions` | `PUT /repos/{owner}/{repo}/branches/{branch}/protection/restrictions/users` | [Set user access restrictions](https://docs.github.com/rest/branches/branch-protection#set-user-access-restrictions) |
| `test_push_webhook` | `POST /repos/{owner}/{repo}/hooks/{hook_id}/tests` | [Test the push repository webhook](https://docs.github.com/rest/repos/webhooks#test-the-push-repository-webhook) |
| `transfer` | `POST /repos/{owner}/{repo}/transfer` | [Transfer a repository](https://docs.github.com/rest/repos/repos#transfer-a-repository) |
| `update` | `PATCH /repos/{owner}/{repo}` | [Update a repository](https://docs.github.com/rest/repos/repos#update-a-repository) |
| `update_branch_protection` | `PUT /repos/{owner}/{repo}/branches/{branch}/protection` | [Update branch protection](https://docs.github.com/rest/branches/branch-protection#update-branch-protection) |
| `update_commit_comment` | `PATCH /repos/{owner}/{repo}/comments/{comment_id}` | [Update a commit comment](https://docs.github.com/rest/commits/comments#update-a-commit-comment) |
| `update_deployment_branch_policy` | `PUT /repos/{owner}/{repo}/environments/{environment_name}/deployment-branch-policies/{branch_policy_id}` | [Update a deployment branch policy](https://docs.github.com/rest/deployments/branch-policies#update-a-deployment-branch-policy) |
| `update_enterprise_ruleset` | `PUT /enterprises/{enterprise}/rulesets/{ruleset_id}` | [Update an enterprise repository ruleset](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/rules#update-an-enterprise-repository-ruleset) |
| `update_information_about_pages_site` | `PUT /repos/{owner}/{repo}/pages` | [Update information about a GitHub Enterprise Cloud Pages site](https://docs.github.com/rest/pages/pages#update-information-about-a-apiname-pages-site) |
| `update_invitation` | `PATCH /repos/{owner}/{repo}/invitations/{invitation_id}` | [Update a repository invitation](https://docs.github.com/rest/collaborators/invitations#update-a-repository-invitation) |
| `update_org_ruleset` | `PUT /orgs/{org}/rulesets/{ruleset_id}` | [Update an organization repository ruleset](https://docs.github.com/rest/orgs/rules#update-an-organization-repository-ruleset) |
| `update_pull_request_review_protection` | `PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_pull_request_reviews` | [Update pull request review protection](https://docs.github.com/rest/branches/branch-protection#update-pull-request-review-protection) |
| `update_release` | `PATCH /repos/{owner}/{repo}/releases/{release_id}` | [Update a release](https://docs.github.com/rest/releases/releases#update-a-release) |
| `update_release_asset` | `PATCH /repos/{owner}/{repo}/releases/assets/{asset_id}` | [Update a release asset](https://docs.github.com/rest/releases/assets#update-a-release-asset) |
| `update_repo_ruleset` | `PUT /repos/{owner}/{repo}/rulesets/{ruleset_id}` | [Update a repository ruleset](https://docs.github.com/rest/repos/rules#update-a-repository-ruleset) |
| `update_status_check_protection` | `PATCH /repos/{owner}/{repo}/branches/{branch}/protection/required_status_checks` | [Update status check protection](https://docs.github.com/rest/branches/branch-protection#update-status-check-protection) |
| `update_webhook` | `PATCH /repos/{owner}/{repo}/hooks/{hook_id}` | [Update a repository webhook](https://docs.github.com/rest/repos/webhooks#update-a-repository-webhook) |
| `update_webhook_config_for_repo` | `PATCH /repos/{owner}/{repo}/hooks/{hook_id}/config` | [Update a webhook configuration for a repository](https://docs.github.com/rest/repos/webhooks#update-a-webhook-configuration-for-a-repository) |
| `upload_release_asset` | `POST /repos/{owner}/{repo}/releases/{release_id}/assets` | [Upload a release asset](https://docs.github.com/rest/releases/assets#upload-a-release-asset) |

## scim

| Method | HTTP | Summary |
| --- | --- | --- |
| `delete_user_from_org` | `DELETE /scim/v2/organizations/{org}/Users/{scim_user_id}` | [Delete a SCIM user from an organization](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#delete-a-scim-user-from-an-organization) |
| `get_provisioning_information_for_user` | `GET /scim/v2/organizations/{org}/Users/{scim_user_id}` | [Get SCIM provisioning information for a user](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#get-scim-provisioning-information-for-a-user) |
| `list_provisioned_identities` | `GET /scim/v2/organizations/{org}/Users` | [List SCIM provisioned identities](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#list-scim-provisioned-identities) |
| `provision_and_invite_user` | `POST /scim/v2/organizations/{org}/Users` | [Provision and invite a SCIM user](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#provision-and-invite-a-scim-user) |
| `set_information_for_provisioned_user` | `PUT /scim/v2/organizations/{org}/Users/{scim_user_id}` | [Update a provisioned organization membership](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#update-a-provisioned-organization-membership) |
| `update_attribute_for_user` | `PATCH /scim/v2/organizations/{org}/Users/{scim_user_id}` | [Update an attribute for a SCIM user](https://docs.github.com/enterprise-cloud@latest/rest/scim/scim#update-an-attribute-for-a-scim-user) |

## search

| Method | HTTP | Summary |
| --- | --- | --- |
| `code` | `GET /search/code` | [Search code](https://docs.github.com/rest/search/search#search-code) |
| `commits` | `GET /search/commits` | [Search commits](https://docs.github.com/rest/search/search#search-commits) |
| `issues_and_pull_requests` | `GET /search/issues` | [Search issues and pull requests](https://docs.github.com/rest/search/search#search-issues-and-pull-requests) |
| `labels` | `GET /search/labels` | [Search labels](https://docs.github.com/rest/search/search#search-labels) |
| `repos` | `GET /search/repositories` | [Search repositories](https://docs.github.com/rest/search/search#search-repositories) |
| `topics` | `GET /search/topics` | [Search topics](https://docs.github.com/rest/search/search#search-topics) |
| `users` | `GET /search/users` | [Search users](https://docs.github.com/rest/search/search#search-users) |

## secret_scanning

| Method | HTTP | Summary |
| --- | --- | --- |
| `bulk_create_enterprise_custom_patterns` | `POST /enterprises/{enterprise}/secret-scanning/custom-patterns` | [Bulk create enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#bulk-create-enterprise-custom-patterns) |
| `bulk_create_org_custom_patterns` | `POST /orgs/{org}/secret-scanning/custom-patterns` | [Bulk create organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-create-organization-custom-patterns) |
| `bulk_create_repo_custom_patterns` | `POST /repos/{owner}/{repo}/secret-scanning/custom-patterns` | [Bulk create repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-create-repository-custom-patterns) |
| `bulk_delete_enterprise_custom_patterns` | `DELETE /enterprises/{enterprise}/secret-scanning/custom-patterns` | [Bulk delete enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#bulk-delete-enterprise-custom-patterns) |
| `bulk_delete_org_custom_patterns` | `DELETE /orgs/{org}/secret-scanning/custom-patterns` | [Bulk delete organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-delete-organization-custom-patterns) |
| `bulk_delete_repo_custom_patterns` | `DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns` | [Bulk delete repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-delete-repository-custom-patterns) |
| `bulk_dry_run_enterprise_custom_patterns` | `POST /enterprises/{enterprise}/secret-scanning/custom-patterns/dry-runs` | [Bulk dry run enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#bulk-dry-run-enterprise-custom-patterns) |
| `bulk_dry_run_org_custom_patterns` | `POST /orgs/{org}/secret-scanning/custom-patterns/dry-runs` | [Bulk dry run organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-dry-run-organization-custom-patterns) |
| `bulk_dry_run_repo_custom_patterns` | `POST /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs` | [Bulk dry run repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#bulk-dry-run-repository-custom-patterns) |
| `cancel_bulk_dry_run_enterprise_custom_patterns` | `DELETE /enterprises/{enterprise}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Cancel bulk dry run for enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#cancel-bulk-dry-run-for-enterprise-custom-patterns) |
| `cancel_bulk_dry_run_org_custom_patterns` | `DELETE /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Cancel bulk dry run for organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#cancel-bulk-dry-run-for-organization-custom-patterns) |
| `cancel_bulk_dry_run_repo_custom_patterns` | `DELETE /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Cancel bulk dry run for repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#cancel-bulk-dry-run-for-repository-custom-patterns) |
| `create_push_protection_bypass` | `POST /repos/{owner}/{repo}/secret-scanning/push-protection-bypasses` | [Create a push protection bypass](https://docs.github.com/rest/secret-scanning/secret-scanning#create-a-push-protection-bypass) |
| `dismiss_bypass_response` | `DELETE /repos/{owner}/{repo}/bypass-responses/secret-scanning/{bypass_response_id}` | [Dismiss a response on a bypass request for secret scanning](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#dismiss-a-response-on-a-bypass-request-for-secret-scanning) |
| `get_alert` | `GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}` | [Get a secret scanning alert](https://docs.github.com/rest/secret-scanning/secret-scanning#get-a-secret-scanning-alert) |
| `get_bulk_dry_run_enterprise_custom_patterns` | `GET /enterprises/{enterprise}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Get bulk dry run status for enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#get-bulk-dry-run-status-for-enterprise-custom-patterns) |
| `get_bulk_dry_run_org_custom_patterns` | `GET /orgs/{org}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Get bulk dry run status for organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#get-bulk-dry-run-status-for-organization-custom-patterns) |
| `get_bulk_dry_run_repo_custom_patterns` | `GET /repos/{owner}/{repo}/secret-scanning/custom-patterns/dry-runs/{dry_run_id}` | [Get bulk dry run status for repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#get-bulk-dry-run-status-for-repository-custom-patterns) |
| `get_bypass_request` | `GET /repos/{owner}/{repo}/bypass-requests/secret-scanning/{bypass_request_number}` | [Get a bypass request for secret scanning](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#get-a-bypass-request-for-secret-scanning) |
| `get_dismissal_request` | `GET /repos/{owner}/{repo}/dismissal-requests/secret-scanning/{alert_number}` | [Get an alert dismissal request for secret scanning](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/alert-dismissal-requests#get-an-alert-dismissal-request-for-secret-scanning) |
| `get_public_monitoring_alert_for_enterprise` | `GET /enterprises/{enterprise}/secret-scanning/public-monitoring-alerts/{alert_number}` | [Get a public monitoring alert for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/secret-scanning#get-a-public-monitoring-alert-for-an-enterprise) |
| `get_scan_history` | `GET /repos/{owner}/{repo}/secret-scanning/scan-history` | [Get secret scanning scan history for a repository](https://docs.github.com/rest/secret-scanning/secret-scanning#get-secret-scanning-scan-history-for-a-repository) |
| `get_security_analysis_settings_for_enterprise` | `GET /enterprises/{enterprise}/code_security_and_analysis` | [Get code security and analysis features for an enterprise *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/code-security-and-analysis#get-code-security-and-analysis-features-for-an-enterprise) |
| `list_alerts_for_enterprise` | `GET /enterprises/{enterprise}/secret-scanning/alerts` | [List secret scanning alerts for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/secret-scanning#list-secret-scanning-alerts-for-an-enterprise) |
| `list_alerts_for_org` | `GET /orgs/{org}/secret-scanning/alerts` | [List secret scanning alerts for an organization](https://docs.github.com/rest/secret-scanning/secret-scanning#list-secret-scanning-alerts-for-an-organization) |
| `list_alerts_for_repo` | `GET /repos/{owner}/{repo}/secret-scanning/alerts` | [List secret scanning alerts for a repository](https://docs.github.com/rest/secret-scanning/secret-scanning#list-secret-scanning-alerts-for-a-repository) |
| `list_enterprise_bypass_requests` | `GET /enterprises/{enterprise}/bypass-requests/secret-scanning` | [List bypass requests for secret scanning for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#list-bypass-requests-for-secret-scanning-for-an-enterprise) |
| `list_enterprise_custom_patterns` | `GET /enterprises/{enterprise}/secret-scanning/custom-patterns` | [List enterprise custom patterns](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#list-enterprise-custom-patterns) |
| `list_enterprise_dismissal_requests` | `GET /enterprises/{enterprise}/dismissal-requests/secret-scanning` | [List alert dismissal requests for secret scanning for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/alert-dismissal-requests#list-alert-dismissal-requests-for-secret-scanning-for-an-enterprise) |
| `list_enterprise_pattern_configs` | `GET /enterprises/{enterprise}/secret-scanning/pattern-configurations` | [List enterprise pattern configurations](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/push-protection#list-enterprise-pattern-configurations) |
| `list_locations_for_alert` | `GET /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}/locations` | [List locations for a secret scanning alert](https://docs.github.com/rest/secret-scanning/secret-scanning#list-locations-for-a-secret-scanning-alert) |
| `list_org_bypass_requests` | `GET /orgs/{org}/bypass-requests/secret-scanning` | [List bypass requests for secret scanning for an org](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#list-bypass-requests-for-secret-scanning-for-an-org) |
| `list_org_custom_patterns` | `GET /orgs/{org}/secret-scanning/custom-patterns` | [List organization custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#list-organization-custom-patterns) |
| `list_org_dismissal_requests` | `GET /orgs/{org}/dismissal-requests/secret-scanning` | [List alert dismissal requests for secret scanning for an org](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/alert-dismissal-requests#list-alert-dismissal-requests-for-secret-scanning-for-an-org) |
| `list_org_pattern_configs` | `GET /orgs/{org}/secret-scanning/pattern-configurations` | [List organization pattern configurations](https://docs.github.com/rest/secret-scanning/push-protection#list-organization-pattern-configurations) |
| `list_public_monitoring_alerts_for_enterprise` | `GET /enterprises/{enterprise}/secret-scanning/public-monitoring-alerts` | [List public monitoring alerts for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/secret-scanning#list-public-monitoring-alerts-for-an-enterprise) |
| `list_repo_bypass_requests` | `GET /repos/{owner}/{repo}/bypass-requests/secret-scanning` | [List bypass requests for secret scanning for a repository](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#list-bypass-requests-for-secret-scanning-for-a-repository) |
| `list_repo_custom_patterns` | `GET /repos/{owner}/{repo}/secret-scanning/custom-patterns` | [List repository custom patterns](https://docs.github.com/rest/secret-scanning/custom-patterns#list-repository-custom-patterns) |
| `list_repo_dismissal_requests` | `GET /repos/{owner}/{repo}/dismissal-requests/secret-scanning` | [List alert dismissal requests for secret scanning for a repository](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/alert-dismissal-requests#list-alert-dismissal-requests-for-secret-scanning-for-a-repository) |
| `patch_security_analysis_settings_for_enterprise` | `PATCH /enterprises/{enterprise}/code_security_and_analysis` | [Update code security and analysis features for an enterprise *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/code-security-and-analysis#update-code-security-and-analysis-features-for-an-enterprise) |
| `post_security_product_enablement_for_enterprise` | `POST /enterprises/{enterprise}/{security_product}/{enablement}` | [Enable or disable a security feature *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/enterprise-admin/code-security-and-analysis#enable-or-disable-a-security-feature) |
| `review_bypass_request` | `PATCH /repos/{owner}/{repo}/bypass-requests/secret-scanning/{bypass_request_number}` | [Review a bypass request for secret scanning](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/delegated-bypass#review-a-bypass-request-for-secret-scanning) |
| `review_dismissal_request` | `PATCH /repos/{owner}/{repo}/dismissal-requests/secret-scanning/{alert_number}` | [Review an alert dismissal request for secret scanning](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/alert-dismissal-requests#review-an-alert-dismissal-request-for-secret-scanning) |
| `update_alert` | `PATCH /repos/{owner}/{repo}/secret-scanning/alerts/{alert_number}` | [Update a secret scanning alert](https://docs.github.com/rest/secret-scanning/secret-scanning#update-a-secret-scanning-alert) |
| `update_enterprise_custom_pattern` | `PATCH /enterprises/{enterprise}/secret-scanning/custom-patterns/{pattern_id}` | [Update an enterprise custom pattern](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/custom-patterns#update-an-enterprise-custom-pattern) |
| `update_enterprise_pattern_configs` | `PATCH /enterprises/{enterprise}/secret-scanning/pattern-configurations` | [Update enterprise pattern configurations](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/push-protection#update-enterprise-pattern-configurations) |
| `update_org_custom_pattern` | `PATCH /orgs/{org}/secret-scanning/custom-patterns/{pattern_id}` | [Update an organization custom pattern](https://docs.github.com/rest/secret-scanning/custom-patterns#update-an-organization-custom-pattern) |
| `update_org_pattern_configs` | `PATCH /orgs/{org}/secret-scanning/pattern-configurations` | [Update organization pattern configurations](https://docs.github.com/rest/secret-scanning/push-protection#update-organization-pattern-configurations) |
| `update_public_monitoring_alert_for_enterprise` | `PATCH /enterprises/{enterprise}/secret-scanning/public-monitoring-alerts/{alert_number}` | [Update a public monitoring alert for an enterprise](https://docs.github.com/enterprise-cloud@latest/rest/secret-scanning/secret-scanning#update-a-public-monitoring-alert-for-an-enterprise) |
| `update_repo_custom_pattern` | `PATCH /repos/{owner}/{repo}/secret-scanning/custom-patterns/{pattern_id}` | [Update a repository custom pattern](https://docs.github.com/rest/secret-scanning/custom-patterns#update-a-repository-custom-pattern) |

## security_advisories

| Method | HTTP | Summary |
| --- | --- | --- |
| `create_fork` | `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/forks` | [Create a temporary private fork](https://docs.github.com/rest/security-advisories/repository-advisories#create-a-temporary-private-fork) |
| `create_private_vulnerability_report` | `POST /repos/{owner}/{repo}/security-advisories/reports` | [Privately report a security vulnerability](https://docs.github.com/rest/security-advisories/repository-advisories#privately-report-a-security-vulnerability) |
| `create_repository_advisory` | `POST /repos/{owner}/{repo}/security-advisories` | [Create a repository security advisory](https://docs.github.com/rest/security-advisories/repository-advisories#create-a-repository-security-advisory) |
| `create_repository_advisory_comment` | `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments` | [Create a repository advisory comment](https://docs.github.com/rest/security-advisories/repository-advisories#create-a-repository-advisory-comment) |
| `create_repository_advisory_cve_request` | `POST /repos/{owner}/{repo}/security-advisories/{ghsa_id}/cve` | [Request a CVE for a repository security advisory](https://docs.github.com/rest/security-advisories/repository-advisories#request-a-cve-for-a-repository-security-advisory) |
| `get_global_advisory` | `GET /advisories/{ghsa_id}` | [Get a global security advisory](https://docs.github.com/rest/security-advisories/global-advisories#get-a-global-security-advisory) |
| `get_repository_advisory` | `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}` | [Get a repository security advisory](https://docs.github.com/rest/security-advisories/repository-advisories#get-a-repository-security-advisory) |
| `get_repository_advisory_comment` | `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}` | [Get a repository advisory comment](https://docs.github.com/rest/security-advisories/repository-advisories#get-a-repository-advisory-comment) |
| `list_global_advisories` | `GET /advisories` | [List global security advisories](https://docs.github.com/rest/security-advisories/global-advisories#list-global-security-advisories) |
| `list_org_repository_advisories` | `GET /orgs/{org}/security-advisories` | [List repository security advisories for an organization](https://docs.github.com/rest/security-advisories/repository-advisories#list-repository-security-advisories-for-an-organization) |
| `list_repository_advisories` | `GET /repos/{owner}/{repo}/security-advisories` | [List repository security advisories](https://docs.github.com/rest/security-advisories/repository-advisories#list-repository-security-advisories) |
| `list_repository_advisory_comments` | `GET /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments` | [List repository security advisory comments](https://docs.github.com/rest/security-advisories/repository-advisories#list-repository-security-advisory-comments) |
| `update_repository_advisory` | `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}` | [Update a repository security advisory](https://docs.github.com/rest/security-advisories/repository-advisories#update-a-repository-security-advisory) |
| `update_repository_advisory_comment` | `PATCH /repos/{owner}/{repo}/security-advisories/{ghsa_id}/comments/{comment_id}` | [Update a repository advisory comment](https://docs.github.com/rest/security-advisories/repository-advisories#update-a-repository-advisory-comment) |

## teams

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_member_legacy` | `PUT /teams/{team_id}/members/{username}` | [Add team member (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#add-team-member-legacy) |
| `add_or_update_membership_for_user_in_org` | `PUT /orgs/{org}/teams/{team_slug}/memberships/{username}` | [Add or update team membership for a user](https://docs.github.com/rest/teams/members#add-or-update-team-membership-for-a-user) |
| `add_or_update_membership_for_user_legacy` | `PUT /teams/{team_id}/memberships/{username}` | [Add or update team membership for a user (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#add-or-update-team-membership-for-a-user-legacy) |
| `add_or_update_repo_permissions_in_org` | `PUT /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}` | [Add or update team repository permissions](https://docs.github.com/rest/teams/teams#add-or-update-team-repository-permissions) |
| `add_or_update_repo_permissions_legacy` | `PUT /teams/{team_id}/repos/{owner}/{repo}` | [Add or update team repository permissions (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#add-or-update-team-repository-permissions-legacy) |
| `check_permissions_for_repo_in_org` | `GET /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}` | [Check team permissions for a repository](https://docs.github.com/rest/teams/teams#check-team-permissions-for-a-repository) |
| `check_permissions_for_repo_legacy` | `GET /teams/{team_id}/repos/{owner}/{repo}` | [Check team permissions for a repository (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#check-team-permissions-for-a-repository-legacy) |
| `create` | `POST /orgs/{org}/teams` | [Create a team](https://docs.github.com/rest/teams/teams#create-a-team) |
| `create_or_update_idp_group_connections_in_org` | `PATCH /orgs/{org}/teams/{team_slug}/team-sync/group-mappings` | [Create or update IdP group connections](https://docs.github.com/enterprise-cloud@latest/rest/teams/team-sync#create-or-update-idp-group-connections) |
| `create_or_update_idp_group_connections_legacy` | `PATCH /teams/{team_id}/team-sync/group-mappings` | [Create or update IdP group connections (Legacy) *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/teams/team-sync#create-or-update-idp-group-connections-legacy) |
| `delete_in_org` | `DELETE /orgs/{org}/teams/{team_slug}` | [Delete a team](https://docs.github.com/rest/teams/teams#delete-a-team) |
| `delete_legacy` | `DELETE /teams/{team_id}` | [Delete a team (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#delete-a-team-legacy) |
| `external_idp_group_info_for_org` | `GET /orgs/{org}/external-group/{group_id}` | [Get an external group](https://docs.github.com/enterprise-cloud@latest/rest/teams/external-groups#get-an-external-group) |
| `get_by_name` | `GET /orgs/{org}/teams/{team_slug}` | [Get a team by name](https://docs.github.com/rest/teams/teams#get-a-team-by-name) |
| `get_legacy` | `GET /teams/{team_id}` | [Get a team (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#get-a-team-legacy) |
| `get_member_legacy` | `GET /teams/{team_id}/members/{username}` | [Get team member (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#get-team-member-legacy) |
| `get_membership_for_user_in_org` | `GET /orgs/{org}/teams/{team_slug}/memberships/{username}` | [Get team membership for a user](https://docs.github.com/rest/teams/members#get-team-membership-for-a-user) |
| `get_membership_for_user_legacy` | `GET /teams/{team_id}/memberships/{username}` | [Get team membership for a user (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#get-team-membership-for-a-user-legacy) |
| `link_external_idp_group_to_team_for_org` | `PATCH /orgs/{org}/teams/{team_slug}/external-groups` | [Update the connection between an external group and a team](https://docs.github.com/enterprise-cloud@latest/rest/teams/external-groups#update-the-connection-between-an-external-group-and-a-team) |
| `list` | `GET /orgs/{org}/teams` | [List teams](https://docs.github.com/rest/teams/teams#list-teams) |
| `list_child_in_org` | `GET /orgs/{org}/teams/{team_slug}/teams` | [List child teams](https://docs.github.com/rest/teams/teams#list-child-teams) |
| `list_child_legacy` | `GET /teams/{team_id}/teams` | [List child teams (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#list-child-teams-legacy) |
| `list_external_idp_groups_for_org` | `GET /orgs/{org}/external-groups` | [List external groups available to an organization](https://docs.github.com/enterprise-cloud@latest/rest/teams/external-groups#list-external-groups-available-to-an-organization) |
| `list_for_authenticated_user` | `GET /user/teams` | [List teams for the authenticated user](https://docs.github.com/rest/teams/teams#list-teams-for-the-authenticated-user) |
| `list_idp_groups_for_legacy` | `GET /teams/{team_id}/team-sync/group-mappings` | [List IdP groups for a team (Legacy) *(deprecated)*](https://docs.github.com/enterprise-cloud@latest/rest/teams/team-sync#list-idp-groups-for-a-team-legacy) |
| `list_idp_groups_for_org` | `GET /orgs/{org}/team-sync/groups` | [List IdP groups for an organization](https://docs.github.com/enterprise-cloud@latest/rest/teams/team-sync#list-idp-groups-for-an-organization) |
| `list_idp_groups_in_org` | `GET /orgs/{org}/teams/{team_slug}/team-sync/group-mappings` | [List IdP groups for a team](https://docs.github.com/enterprise-cloud@latest/rest/teams/team-sync#list-idp-groups-for-a-team) |
| `list_linked_external_idp_groups_to_team_for_org` | `GET /orgs/{org}/teams/{team_slug}/external-groups` | [List a connection between an external group and a team](https://docs.github.com/enterprise-cloud@latest/rest/teams/external-groups#list-a-connection-between-an-external-group-and-a-team) |
| `list_members_in_org` | `GET /orgs/{org}/teams/{team_slug}/members` | [List team members](https://docs.github.com/rest/teams/members#list-team-members) |
| `list_members_legacy` | `GET /teams/{team_id}/members` | [List team members (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#list-team-members-legacy) |
| `list_pending_invitations_in_org` | `GET /orgs/{org}/teams/{team_slug}/invitations` | [List pending team invitations](https://docs.github.com/rest/teams/members#list-pending-team-invitations) |
| `list_pending_invitations_legacy` | `GET /teams/{team_id}/invitations` | [List pending team invitations (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#list-pending-team-invitations-legacy) |
| `list_repos_in_org` | `GET /orgs/{org}/teams/{team_slug}/repos` | [List team repositories](https://docs.github.com/rest/teams/teams#list-team-repositories) |
| `list_repos_legacy` | `GET /teams/{team_id}/repos` | [List team repositories (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#list-team-repositories-legacy) |
| `remove_member_legacy` | `DELETE /teams/{team_id}/members/{username}` | [Remove team member (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#remove-team-member-legacy) |
| `remove_membership_for_user_in_org` | `DELETE /orgs/{org}/teams/{team_slug}/memberships/{username}` | [Remove team membership for a user](https://docs.github.com/rest/teams/members#remove-team-membership-for-a-user) |
| `remove_membership_for_user_legacy` | `DELETE /teams/{team_id}/memberships/{username}` | [Remove team membership for a user (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/members#remove-team-membership-for-a-user-legacy) |
| `remove_repo_in_org` | `DELETE /orgs/{org}/teams/{team_slug}/repos/{owner}/{repo}` | [Remove a repository from a team](https://docs.github.com/rest/teams/teams#remove-a-repository-from-a-team) |
| `remove_repo_legacy` | `DELETE /teams/{team_id}/repos/{owner}/{repo}` | [Remove a repository from a team (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#remove-a-repository-from-a-team-legacy) |
| `unlink_external_idp_group_from_team_for_org` | `DELETE /orgs/{org}/teams/{team_slug}/external-groups` | [Remove the connection between an external group and a team](https://docs.github.com/enterprise-cloud@latest/rest/teams/external-groups#remove-the-connection-between-an-external-group-and-a-team) |
| `update_in_org` | `PATCH /orgs/{org}/teams/{team_slug}` | [Update a team](https://docs.github.com/rest/teams/teams#update-a-team) |
| `update_legacy` | `PATCH /teams/{team_id}` | [Update a team (Legacy) *(deprecated)*](https://docs.github.com/rest/teams/teams#update-a-team-legacy) |

## users

| Method | HTTP | Summary |
| --- | --- | --- |
| `add_email_for_authenticated_user` | `POST /user/emails` | [Add an email address for the authenticated user](https://docs.github.com/rest/users/emails#add-an-email-address-for-the-authenticated-user) |
| `add_social_account_for_authenticated_user` | `POST /user/social_accounts` | [Add social accounts for the authenticated user](https://docs.github.com/rest/users/social-accounts#add-social-accounts-for-the-authenticated-user) |
| `block` | `PUT /user/blocks/{username}` | [Block a user](https://docs.github.com/rest/users/blocking#block-a-user) |
| `check_blocked` | `GET /user/blocks/{username}` | [Check if a user is blocked by the authenticated user](https://docs.github.com/rest/users/blocking#check-if-a-user-is-blocked-by-the-authenticated-user) |
| `check_following_for_user` | `GET /users/{username}/following/{target_user}` | [Check if a user follows another user](https://docs.github.com/rest/users/followers#check-if-a-user-follows-another-user) |
| `check_person_is_followed_by_authenticated` | `GET /user/following/{username}` | [Check if a person is followed by the authenticated user](https://docs.github.com/rest/users/followers#check-if-a-person-is-followed-by-the-authenticated-user) |
| `create_gpg_key_for_authenticated_user` | `POST /user/gpg_keys` | [Create a GPG key for the authenticated user](https://docs.github.com/rest/users/gpg-keys#create-a-gpg-key-for-the-authenticated-user) |
| `create_issue_field_for_authenticated_user` | `POST /user/issue-fields` | [Create an issue field](https://docs.github.com/rest/users/issue-fields#create-an-issue-field) |
| `create_issue_type_for_authenticated_user` | `POST /user/issue-types` | [Create an issue type](https://docs.github.com/rest/users/issue-types#create-an-issue-type) |
| `create_public_ssh_key_for_authenticated_user` | `POST /user/keys` | [Create a public SSH key for the authenticated user](https://docs.github.com/rest/users/keys#create-a-public-ssh-key-for-the-authenticated-user) |
| `create_ssh_signing_key_for_authenticated_user` | `POST /user/ssh_signing_keys` | [Create a SSH signing key for the authenticated user](https://docs.github.com/rest/users/ssh-signing-keys#create-a-ssh-signing-key-for-the-authenticated-user) |
| `delete_attestations_bulk` | `POST /users/{username}/attestations/delete-request` | [Delete attestations in bulk](https://docs.github.com/rest/users/attestations#delete-attestations-in-bulk) |
| `delete_attestations_by_id` | `DELETE /users/{username}/attestations/{attestation_id}` | [Delete attestations by ID](https://docs.github.com/rest/users/attestations#delete-attestations-by-id) |
| `delete_attestations_by_subject_digest` | `DELETE /users/{username}/attestations/digest/{subject_digest}` | [Delete attestations by subject digest](https://docs.github.com/rest/users/attestations#delete-attestations-by-subject-digest) |
| `delete_email_for_authenticated_user` | `DELETE /user/emails` | [Delete an email address for the authenticated user](https://docs.github.com/rest/users/emails#delete-an-email-address-for-the-authenticated-user) |
| `delete_gpg_key_for_authenticated_user` | `DELETE /user/gpg_keys/{gpg_key_id}` | [Delete a GPG key for the authenticated user](https://docs.github.com/rest/users/gpg-keys#delete-a-gpg-key-for-the-authenticated-user) |
| `delete_issue_field_for_authenticated_user` | `DELETE /user/issue-fields/{issue_field_id}` | [Delete an issue field](https://docs.github.com/rest/users/issue-fields#delete-an-issue-field) |
| `delete_issue_type_for_authenticated_user` | `DELETE /user/issue-types/{issue_type_id}` | [Delete an issue type](https://docs.github.com/rest/users/issue-types#delete-an-issue-type) |
| `delete_public_ssh_key_for_authenticated_user` | `DELETE /user/keys/{key_id}` | [Delete a public SSH key for the authenticated user](https://docs.github.com/rest/users/keys#delete-a-public-ssh-key-for-the-authenticated-user) |
| `delete_social_account_for_authenticated_user` | `DELETE /user/social_accounts` | [Delete social accounts for the authenticated user](https://docs.github.com/rest/users/social-accounts#delete-social-accounts-for-the-authenticated-user) |
| `delete_ssh_signing_key_for_authenticated_user` | `DELETE /user/ssh_signing_keys/{ssh_signing_key_id}` | [Delete an SSH signing key for the authenticated user](https://docs.github.com/rest/users/ssh-signing-keys#delete-an-ssh-signing-key-for-the-authenticated-user) |
| `follow` | `PUT /user/following/{username}` | [Follow a user](https://docs.github.com/rest/users/followers#follow-a-user) |
| `get_authenticated` | `GET /user` | [Get the authenticated user](https://docs.github.com/rest/users/users#get-the-authenticated-user) |
| `get_by_id` | `GET /user/{account_id}` | [Get a user using their ID](https://docs.github.com/rest/users/users#get-a-user-using-their-id) |
| `get_by_username` | `GET /users/{username}` | [Get a user](https://docs.github.com/rest/users/users#get-a-user) |
| `get_context_for_user` | `GET /users/{username}/hovercard` | [Get contextual information for a user](https://docs.github.com/rest/users/users#get-contextual-information-for-a-user) |
| `get_gpg_key_for_authenticated_user` | `GET /user/gpg_keys/{gpg_key_id}` | [Get a GPG key for the authenticated user](https://docs.github.com/rest/users/gpg-keys#get-a-gpg-key-for-the-authenticated-user) |
| `get_public_ssh_key_for_authenticated_user` | `GET /user/keys/{key_id}` | [Get a public SSH key for the authenticated user](https://docs.github.com/rest/users/keys#get-a-public-ssh-key-for-the-authenticated-user) |
| `get_ssh_signing_key_for_authenticated_user` | `GET /user/ssh_signing_keys/{ssh_signing_key_id}` | [Get an SSH signing key for the authenticated user](https://docs.github.com/rest/users/ssh-signing-keys#get-an-ssh-signing-key-for-the-authenticated-user) |
| `list` | `GET /users` | [List users](https://docs.github.com/rest/users/users#list-users) |
| `list_attestations` | `GET /users/{username}/attestations/{subject_digest}` | [List attestations](https://docs.github.com/rest/users/attestations#list-attestations) |
| `list_attestations_bulk` | `POST /users/{username}/attestations/bulk-list` | [List attestations by bulk subject digests](https://docs.github.com/rest/users/attestations#list-attestations-by-bulk-subject-digests) |
| `list_blocked_by_authenticated_user` | `GET /user/blocks` | [List users blocked by the authenticated user](https://docs.github.com/rest/users/blocking#list-users-blocked-by-the-authenticated-user) |
| `list_emails_for_authenticated_user` | `GET /user/emails` | [List email addresses for the authenticated user](https://docs.github.com/rest/users/emails#list-email-addresses-for-the-authenticated-user) |
| `list_followed_by_authenticated_user` | `GET /user/following` | [List the people the authenticated user follows](https://docs.github.com/rest/users/followers#list-the-people-the-authenticated-user-follows) |
| `list_followers_for_authenticated_user` | `GET /user/followers` | [List followers of the authenticated user](https://docs.github.com/rest/users/followers#list-followers-of-the-authenticated-user) |
| `list_followers_for_user` | `GET /users/{username}/followers` | [List followers of a user](https://docs.github.com/rest/users/followers#list-followers-of-a-user) |
| `list_following_for_user` | `GET /users/{username}/following` | [List the people a user follows](https://docs.github.com/rest/users/followers#list-the-people-a-user-follows) |
| `list_gpg_keys_for_authenticated_user` | `GET /user/gpg_keys` | [List GPG keys for the authenticated user](https://docs.github.com/rest/users/gpg-keys#list-gpg-keys-for-the-authenticated-user) |
| `list_gpg_keys_for_user` | `GET /users/{username}/gpg_keys` | [List GPG keys for a user](https://docs.github.com/rest/users/gpg-keys#list-gpg-keys-for-a-user) |
| `list_issue_fields_for_authenticated_user` | `GET /user/issue-fields` | [List issue fields](https://docs.github.com/rest/users/issue-fields#list-issue-fields) |
| `list_issue_types_for_authenticated_user` | `GET /user/issue-types` | [List issue types](https://docs.github.com/rest/users/issue-types#list-issue-types) |
| `list_public_emails_for_authenticated_user` | `GET /user/public_emails` | [List public email addresses for the authenticated user](https://docs.github.com/rest/users/emails#list-public-email-addresses-for-the-authenticated-user) |
| `list_public_keys_for_user` | `GET /users/{username}/keys` | [List public keys for a user](https://docs.github.com/rest/users/keys#list-public-keys-for-a-user) |
| `list_public_ssh_keys_for_authenticated_user` | `GET /user/keys` | [List public SSH keys for the authenticated user](https://docs.github.com/rest/users/keys#list-public-ssh-keys-for-the-authenticated-user) |
| `list_social_accounts_for_authenticated_user` | `GET /user/social_accounts` | [List social accounts for the authenticated user](https://docs.github.com/rest/users/social-accounts#list-social-accounts-for-the-authenticated-user) |
| `list_social_accounts_for_user` | `GET /users/{username}/social_accounts` | [List social accounts for a user](https://docs.github.com/rest/users/social-accounts#list-social-accounts-for-a-user) |
| `list_ssh_signing_keys_for_authenticated_user` | `GET /user/ssh_signing_keys` | [List SSH signing keys for the authenticated user](https://docs.github.com/rest/users/ssh-signing-keys#list-ssh-signing-keys-for-the-authenticated-user) |
| `list_ssh_signing_keys_for_user` | `GET /users/{username}/ssh_signing_keys` | [List SSH signing keys for a user](https://docs.github.com/rest/users/ssh-signing-keys#list-ssh-signing-keys-for-a-user) |
| `set_primary_email_visibility_for_authenticated_user` | `PATCH /user/email/visibility` | [Set primary email visibility for the authenticated user](https://docs.github.com/rest/users/emails#set-primary-email-visibility-for-the-authenticated-user) |
| `unblock` | `DELETE /user/blocks/{username}` | [Unblock a user](https://docs.github.com/rest/users/blocking#unblock-a-user) |
| `unfollow` | `DELETE /user/following/{username}` | [Unfollow a user](https://docs.github.com/rest/users/followers#unfollow-a-user) |
| `update_authenticated` | `PATCH /user` | [Update the authenticated user](https://docs.github.com/rest/users/users#update-the-authenticated-user) |
| `update_issue_field_for_authenticated_user` | `PATCH /user/issue-fields/{issue_field_id}` | [Update an issue field](https://docs.github.com/rest/users/issue-fields#update-an-issue-field) |
| `update_issue_type_for_authenticated_user` | `PUT /user/issue-types/{issue_type_id}` | [Update an issue type](https://docs.github.com/rest/users/issue-types#update-an-issue-type) |
