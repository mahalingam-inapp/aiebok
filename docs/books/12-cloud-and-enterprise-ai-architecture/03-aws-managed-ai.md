# 12.3 — AWS Managed AI

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="03-aws-managed-ai.md">AWS and Azure implementations · Lecture 3 of 6</p>

[← Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Azure Managed AI →](04-azure-managed-ai.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - [Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md)
    - [Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md)

    **AWS and Azure implementations**

    - **AWS Managed AI** (current)
    - [Azure Managed AI](04-azure-managed-ai.md)

    **Portability and operating model**

    - [Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md)
    - [Enterprise Operating Model](06-enterprise-operating-model.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Map foundation models, ML lifecycle, retrieval, serverless compute, containers, workflow, identity, storage, and monitoring to AWS services.

## Plan a dependency failure before choosing a managed stack

One embedding service falls behind during a reindex. Field staff could still use approved keyword search to locate procedures.

Tie each managed dependency to a service boundary and test a reduced-capability path. Compare recovery and observability as part of platform selection, alongside cost and ease of provisioning.

!!! note "Enduring principle"
    Start with logical capabilities; use managed services where their constraints match the system.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>AWS workload</li><li>Scope a workload IAM role</li><li>Connect Bedrock and approved evidence</li><li>Verify telemetry and recovery</li></ol>

## Core concepts

### Amazon Bedrock

Amazon Bedrock provides managed access to foundation models from multiple providers via unified AWS APIs with IAM integration and private networking. See the [Amazon Bedrock concept card](../../concepts/cards/amazon-bedrock.md).

**Example:** Invoke Claude and Titan through Bedrock in VPC without exposing keys on laptops.

**Evidence of understanding:** Compare Bedrock latency and cost versus self-hosted on same region for target workload.

### SageMaker

Amazon SageMaker covers ML training, tuning, hosting, and monitoring for custom and foundation models on AWS. See the [SageMaker concept card](../../concepts/cards/sagemaker.md).

**Example:** Fine-tune and deploy custom classifier on SageMaker endpoint with autoscaling and Model Monitor.

**Evidence of understanding:** Document training job config hash linked to endpoint version in registry.

### OpenSearch

Amazon OpenSearch supports lexical, vector, and hybrid search with k-NN indexes for RAG on AWS. See the [OpenSearch concept card](../../concepts/cards/opensearch.md).

**Example:** OpenSearch k-NN index stores policy embeddings filtered by IAM-scoped document metadata.

**Evidence of understanding:** Benchmark recall@10 and p95 query latency on OpenSearch versus managed alternative.

### Lambda And Eks

AWS Lambda and EKS provide serverless functions and Kubernetes clusters for AI orchestration, agents, and custom servers. See the [Lambda And Eks concept card](../../concepts/cards/lambda-and-eks.md).

**Example:** Lambda handles lightweight ingest triggers; EKS hosts vLLM GPU workloads with Karpenter scaling.

**Evidence of understanding:** Map workload to Lambda versus EKS based on duration, GPU need, and cold-start tolerance.

### Cloudwatch And Iam

CloudWatch and IAM deliver AWS monitoring, alerting, and access control for AI workloads—metrics, logs, roles, policies. See the [Cloudwatch And Iam concept card](../../concepts/cards/cloudwatch-and-iam.md).

**Example:** IAM role grants Bedrock invoke only; CloudWatch alarm on 5xx rate triggers runbook.

**Evidence of understanding:** Least-privilege IAM review quarterly; zero overly broad bedrock:* on human roles.

## Worked example

**Situation:** Organization standardizes on AWS; team maps enterprise RAG design to Bedrock, OpenSearch, Lambda/EKS, IAM, CloudWatch.

**Baseline:** Lift-and-shift generic diagram with wrong service couplings.

**Application:** Map each logical component to AWS managed services, estimate trade-offs (ops vs control), document IAM boundaries, cost drivers, and gaps needing custom code.

**Test cases:** (1) Normal: Bedrock invoke with IAM role. (2) Boundary: OpenSearch Serverless vs managed cluster for ACL needs. (3) Adversarial: overly broad IAM policy on Lambda retriever.

**Measurement:** Architecture review score, IAM least-privilege pass, estimated monthly cost at 1M queries.

**Design question:** When would EKS beat Lambda for the tool execution layer?

## Worked walkthrough

### Map separate AWS responsibilities in a policy assistant

Bedrock can provide access to a managed model. OpenSearch can index and return relevant passages. The application runtime may use Lambda or EKS depending on request duration and operating needs. IAM controls AWS principals and their access to resources. The product still needs a rule connecting the user's verified scope to the documents they may see.

Draw one request. The runtime uses an assigned role to query the index. Before adding its results to a model request, apply the document-level access policy. Record approved stage metrics in the telemetry path. Model permissions and trace access are additional controls that should be reviewable separately.

Use an allowed and a restricted document with similar wording to test the mapping. Specify the expected runtime identity and region, then verify both using the configured environment if you deploy it. A paper replay is adequate for the design exercise, while live authorization and quotas need environment-specific checks.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
mapping = {"models": "Bedrock", "search": "OpenSearch", "compute": "Lambda/EKS", "identity": "IAM"}
for cap, svc in mapping.items():
    print(f"{cap} -> {svc}")
```

## Engineering practice

Use the example AWS mapping for a synthetic policy assistant. Add a test for which runtime identity can read which record. Keep deployment optional.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.3](../../labs/1203-aws-managed-ai.md) for the local commands and test scaffold.

## Knowledge check

1. In the example mapping, which AWS service supplies model access and which supplies search?
2. Does creating an OpenSearch index automatically enforce document permissions?
3. What deployment evidence would verify the mapped design?

??? question "Answer guidance"
    1. Bedrock supplies model access and OpenSearch supplies search.
    2. No. Configure and test the application and search authorization path.
    3. Replay allowed and denied requests with the actual runtime identity and verify the configured region.

## Failure clinic

**Diagnosis exercise:** Does creating an OpenSearch index automatically enforce document permissions?

??? question "Diagnosis guidance"
    No. Configure and test the application and search authorization path.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[← Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Azure Managed AI →](04-azure-managed-ai.md)
{: .study-directions .study-directions--footer }
