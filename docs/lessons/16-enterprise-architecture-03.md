# AWS Managed AI

**Lesson ID:** `16-enterprise-architecture-03`

## Objective

Map foundation models, ML lifecycle, retrieval, serverless compute, containers, workflow, identity, storage, and monitoring to AWS services.

## Read

- Primary: [AWS Managed AI](../books/12-cloud-and-enterprise-ai-architecture/03-aws-managed-ai.md)

## Core concepts

- [Amazon Bedrock](../concepts/cards/amazon-bedrock.md)
- [SageMaker](../concepts/cards/sagemaker.md)
- [OpenSearch](../concepts/cards/opensearch.md)

## Exercise

Use the example AWS mapping for a synthetic policy assistant. Add a test for which runtime identity can read which record. Keep deployment optional.

## Practice

- [Run the matching lab](../labs/1203-aws-managed-ai.md).

## Check yourself

1. In the example mapping, which AWS service supplies model access and which supplies search?
2. Does creating an OpenSearch index automatically enforce document permissions?
3. What deployment evidence would verify the mapped design?

??? question "Answer guidance"
    1. Bedrock supplies model access and OpenSearch supplies search.
    2. No. Configure and test the application and search authorization path.
    3. Replay allowed and denied requests with the actual runtime identity and verify the configured region.
