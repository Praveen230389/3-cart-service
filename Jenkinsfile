@Library('jenkins-shared-library@main') _

buildAndDeployService(
  serviceName: 'cart-service',
  ecrRepo: 'ecommerce-cart-service',
  helmValuesFile: '5-gitops-infra-and-helm/helm-charts/ecommerce-microservice-chart/values-cart.yaml',
  awsRegion: 'ap-south-1',
  testCommand: 'python3 -m py_compile app/main.py',
  sonarProjectKey: 'ecommerce-cart-service',
  gitopsRepoUrl: 'github.com/Praveen230389/5-gitops-infra-and-helm.git'
)
