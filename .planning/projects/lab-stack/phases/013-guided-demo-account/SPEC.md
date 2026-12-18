# Guided demo identity provisioning

Provision a dedicated `demo` identity in `tenant-demo` through the existing Keycloak setup. Local credentials are stable in the operator volume. A hosted realm receives the account only when the operator supplies an explicit demo password through the existing client-sync path. Existing identities remain intact.
