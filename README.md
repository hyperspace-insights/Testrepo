## Steps

### Pulumi

Use Pulumi to create new namespace(s) in the cluster

### ArgoCD Configuration

The user management and the OIDC configuration are done in ArgoCD. Follow these steps to configure ArgoCD:

- This is an one-time manual operation.
- Enable OIDC authentication for ArgoCD by adding the Cloud Identity Service of the Hyperspace as an identity provider
- Create an application named insights-kyma-dev in the [hyperspacedev](https://hyperspacedev.accounts.ondemand.com/admin/) tenant.
- Add redirect URI and the dashboard URL to the created application in the hyperspace tenant. Detailed instructions can be found in the [IAS OIDC Configuration Documentation from ArgoCD as a Service](https://github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/ias-oidc-configuration.md).
- Generate a client ID and client secret for the application, which are valid for one year and must be regenerated thereafter.
- Store the clientID and clientSecret in the [passvault](https://password.wdf.sap.corp/passvault/#/pwd/0000419809).
- Create an argoCd service instance and a service binding for it, following the documentation [here](https://github.tools.sap/ArgoCDaaS/user-docs#create-service-instance) and [here](https://github.tools.sap/ArgoCDaaS/user-docs#create-service-binding) respectively.
- Update the dashboard URL in the hyperspacedev under the insights-kyma-dev application's redirect URI.
- Install the ArgoCD GitHub app in the GitHub organization and connect ArgoCD to the GitHub organization.
- Connect ArgoCD as a service to the k8s cluster using the ArgoCD CLI. Instructions [here](https://- github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/register-cluster-application.md).
  Ensure the context follows the convention:
  insights-kyma-dev
  insights-kyma-prod
  insights-kyma-stage
- Configure the webhook in i2-infra for ArgoCD as per the instructions [here](https://github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/webhooks-guide.md).
- Access logs in the cluster of ArgoCD as a service following the guide [here](https://github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/k8s-api-access.md).
  Important: Ensure that the ArgoCD service instance is created in a different namespace from the one ArgoCD manages.
- **User Management** Create two groups in the hyperspace tenant: one with admin access and one with read-only access. Instructions can be found [here](https://github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/ias-oidc-configuration.md#create-user-group).

#### Registration of kyma cluster in ArgoCD

1. login with argocd CLI `argocd login 0f2308c9a4d59a.sister.argocdaas.shoot.live.k8s-hana.ondemand.com --sso` # note that there is no `https://` in the URL
2. register the kyma cluster with the context `insights-kyma-dev` using the command `argocd cluster add insights-kyma-dev` # note that the context name is manually changed to `insights-kyma-dev`

#### Registration of repository in ArgoCD

1. settings -> repositories -> connect repository
2. choose via github app and select `GitHub Enterprise`
3. enter the github enterprise URL `https://github.tools.sap/api/v3`
4. project name `default`
5. repository url is `https://github.tools.sap/intelligent-insights/i2-infra`
6. Enter ArgoCD GithUb app ID and installation ID and private key
7. Important: make sure to select `save as credential template` instead of `connect`

### Now you can create the ArgoCD application for the i2-infra repository 🚀

The link to the ArgoCD dashboard of the kyma k8s in `sapit-tools-dev-madrill` can be found [here](https://b68565f4a73b4a.sister.argocdaas.shoot.live.k8s-hana.ondemand.com/)

## ArgoCD manifests (Application, ApplicationSet, ApplicationSetTemplate)

- We have only restricted access to the kubernetes cluster where BTP ArgoCDaas is running. link to the documentation [here](https://github.tools.sap/ArgoCDaaS/user-docs/blob/main/how-tos/k8s-api-access.md)
- As we have only restricted access, the tools like `k9s` and `openlens` are not working. So, we have to use the `kubectl` commands to check the argocd manifests if needed.
  example:

```shell
kubectl get application --namespace=sf-b68565f4-73b4-4a3f-b5db-e94cb065b290 -o yaml # for madrill dev.
```
