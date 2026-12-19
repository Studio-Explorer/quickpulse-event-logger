# quickpulse-event-logger
Event-driven server less logger using AWS SQS, Lambda, and for database (DynamoDB)
# QuickPulse — Event-Driven Logger

A serverless event logger built on AWS using **SQS -> Lambda -> DynamoDB** in `eu-north-1`.

## AWS Resources
- **Region:** `eu-north-1` (Europe - Stockholm)
- **SQS Queue:** `Quick-plus-queue`
- **Lambda Function:** `Quickpluse-Worker` (Python, env var `TABLE_NAME=QuickPulseEvents`)
- **DynamoDB Table:** `QuickPulseEvents` (Partition key: `EventId`, Sort key: `CreateAt`)
- **IAM Role:** `quickpulse-lambda-role`

## How It Works
1. A JSON message is sent to `Quick-plus-queue`.
2. SQS triggers the `Quickpluse-Worker` Lambda function.
3. Lambda parses the message, generates a UUID `EventId` and UTC `CreateAt` timestamp, and writes the item to `QuickPulseEvents`.

## Sample Test Payload
```json
{
  "source": "college-lab",
  "message": "first live quickpulse event"
}
4. Click **Commit changes...** -> **Commit changes**.

---

### Step 4: Quick Check
* You should now see both `lambda_function.py` and `README.md` on your repository page.
* Never upload `.env` files, AWS access keys, or screenshots showing sensitive account credentials.

Let me know once you've created the repository or if you get stuck on any step!
