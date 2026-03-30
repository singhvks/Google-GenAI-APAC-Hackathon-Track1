#!/bin/bash

# Load environment variables
if [ -f .env ]; then
    # Filter out empty lines and comments, then export
    export $(grep -v '^#' .env | xargs)
fi

# Ensure PROJECT_ID is set
if [ -z "$PROJECT_ID" ]; then
    echo "❌ Error: PROJECT_ID is not set in .env"
    exit 1
fi

echo "🚀 Deploying Personal Assistant to Cloud Run..."
echo "Project: $PROJECT_ID"

# Using gcloud run deploy --source .
# This uses the local Dockerfile to build the image via Cloud Build
# and then deploys it to Cloud Run.
gcloud run deploy personal-assistant \
  --source . \
  --project "$PROJECT_ID" \
  --region asia-south1 \
  --memory 2Gi \
  --allow-unauthenticated \
  --set-env-vars "GEMINI_API_KEY=$GEMINI_API_KEY,MODEL=$MODEL"

echo "✅ Deployment complete!"
