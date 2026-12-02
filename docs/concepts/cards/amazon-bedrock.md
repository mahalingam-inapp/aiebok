# Amazon Bedrock

## Core explanation

Amazon Bedrock provides managed access to foundation models from multiple providers via unified AWS APIs with IAM integration and private networking.

## Example

Invoke Claude and Titan through Bedrock in VPC without exposing keys on laptops.

## Check your understanding

Compare Bedrock latency and cost versus self-hosted on same region for target workload.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Cloudwatch And Iam](../../concepts/cards/cloudwatch-and-iam.md)
- [Lambda And Eks](../../concepts/cards/lambda-and-eks.md)
- [Opensearch](../../concepts/cards/opensearch.md)
- [Sagemaker](../../concepts/cards/sagemaker.md)

## Related chapters

- [03 Aws Managed Ai](../../books/12-cloud-and-enterprise-ai-architecture/03-aws-managed-ai.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
