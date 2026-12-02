# Opensearch

## Core explanation

Amazon OpenSearch supports lexical, vector, and hybrid search with k-NN indexes for RAG on AWS.

## Example

OpenSearch k-NN index stores policy embeddings filtered by IAM-scoped document metadata.

## Check your understanding

Benchmark recall@10 and p95 query latency on OpenSearch versus managed alternative.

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
- [Lambda And Eks](../../concepts/cards/lambda-and-eks.md)
- [Sagemaker](../../concepts/cards/sagemaker.md)

## Related chapters

- [03 Aws Managed Ai](../../books/12-cloud-and-enterprise-ai-architecture/03-aws-managed-ai.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
