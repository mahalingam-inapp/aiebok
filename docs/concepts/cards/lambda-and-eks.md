# Lambda And Eks

## Core explanation

AWS Lambda and EKS provide serverless functions and Kubernetes clusters for AI orchestration, agents, and custom servers.

## Example

Lambda handles lightweight ingest triggers; EKS hosts vLLM GPU workloads with Karpenter scaling.

## Check your understanding

Map workload to Lambda versus EKS based on duration, GPU need, and cold-start tolerance.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Amazon Bedrock](../../concepts/cards/amazon-bedrock.md)
- [Cloudwatch And Iam](../../concepts/cards/cloudwatch-and-iam.md)
- [Opensearch](../../concepts/cards/opensearch.md)
- [Sagemaker](../../concepts/cards/sagemaker.md)

## Related chapters

- [03 Aws Managed Ai](../../books/12-cloud-and-enterprise-ai-architecture/03-aws-managed-ai.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
