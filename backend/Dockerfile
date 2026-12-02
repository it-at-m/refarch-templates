# Note: For base images an architecture-agnostic SHA is always preferred, see https://refarch.oss.muenchen.de/templates/deploy.html#docker-images for more info.

# For documentation see https://rh-openjdk.github.io/redhat-openjdk-containers/
FROM registry.access.redhat.com/ubi10/openjdk-25-runtime:1.24-23@sha256:2ae7ec188336501d8be84045495c742708fe931a0d8e919f821f27af3a537ca5

# Copy runnable jar to deployments
COPY target/*.jar /deployments/application.jar