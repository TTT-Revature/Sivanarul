# 05. MongoDB Atlas Cluster Setup

## 1. Learning objectives

By the end of this topic, you should be able to:

- Explain MongoDB Atlas.
- Understand clusters, database users and network access.
- Create an Atlas deployment.
- Connect to Atlas using `mongosh` or a MongoDB application.

## 2. What is MongoDB Atlas?

**MongoDB Atlas** is MongoDB's managed cloud database service.

Instead of installing and maintaining the database server yourself, you create a cloud deployment through Atlas. MongoDB manages much of the underlying infrastructure and operational work, depending on the selected service and configuration.

Analogy:

- Local MongoDB → you manage the database server on your own computer.
- MongoDB Atlas → the database runs in a managed cloud environment that you access over a network.

Official website: https://www.mongodb.com/atlas

## 3. What is a cluster?

A cluster is the Atlas database deployment that provides the database environment for your application.

Your Atlas cluster can contain databases, and each database can contain collections and documents.

```mermaid
flowchart TD
    A[MongoDB Atlas account] --> B[Project]
    B --> C[Cluster / deployment]
    C --> D[Database]
    D --> E[Collection]
    E --> F[Documents]
    G[Application] --> H[Connection string]
    H --> C
```

Atlas product options and deployment names can change. Choose a deployment tier that fits your learning needs and review the displayed pricing before creating paid resources.

## 4. Create an Atlas account and project

1. Visit https://www.mongodb.com/atlas
2. Sign up or sign in.
3. Create a project for your application or learning work.
4. Open the project's database deployment section.
5. Choose the deployment option available for your account and region.
6. Select a cloud provider and region.
7. Review the tier, estimated cost and configuration before deploying.

A free option may be available in eligible regions and accounts. Availability and naming can change, so check the current Atlas screen.

## 5. Configure database access

A database user is an identity used by a client to authenticate with the database.

1. Open the project's database access or security section.
2. Add a database user.
3. Choose a username.
4. Set a strong password.
5. Grant only the permissions required for your application or practice.
6. Save the user.

Important: An Atlas website login and a database user are not the same thing. Your application connection string uses the database user's credentials.

Never publish your database password in GitHub or share it in screenshots.

## 6. Configure network access

Atlas restricts which IP addresses can connect to the deployment.

1. Open Network Access in the Atlas project.
2. Add the public IP address from which you will connect.
3. Save the rule.
4. Wait for the rule to become active.

Avoid allowing access from `0.0.0.0/0` for a real application unless you fully understand the exposure and have suitable additional security controls. A broad IP rule allows connection attempts from any IPv4 address, subject to authentication and other controls.

## 7. Get the connection string

1. Open your database deployment.
2. Select Connect.
3. Choose the connection method, such as MongoDB Shell or Drivers.
4. Copy the connection string shown by Atlas.
5. Replace the placeholder username and password with your database user's credentials when required.

A connection string generally looks like this:

```text
mongodb+srv://<username>:<password>@<cluster-host>/<database>?retryWrites=true&w=majority
```

This is a format example, not a real connection string. Use the exact string provided by your Atlas deployment.

Special characters in a username or password may need percent-encoding in a URI. Prefer a secure secret-management approach rather than hardcoding credentials.

## 8. Connect using mongosh

If you selected the Shell connection option, Atlas provides a command suitable for your deployment.

It commonly follows this pattern:

```bash
mongosh "mongodb+srv://<cluster-host>/<database>" --username <username>
```

Enter the password when prompted if the command supports that workflow. Do not paste a real password into a shared terminal, source file or chat.

After connecting, test:

```javascript
db.runCommand({ ping: 1 })
```

Then try:

```javascript
show dbs
```

The databases visible to you depend on the user's permissions and whether they contain data.

## 9. Connect from a Python application

Install the official Python driver:

```bash
python -m pip install pymongo
```

Use an environment variable to keep the URI out of source code:

```python
import os
from pymongo import MongoClient

uri = os.environ["MONGODB_URI"]

client = MongoClient(uri)
database = client["college"]

print(client.admin.command("ping"))
```

Set `MONGODB_URI` in your local environment or secret manager using the connection string from Atlas. Do not commit `.env` files containing secrets.

## 10. Common connection problems

| Problem | Possible check |
|---|---|
| Authentication failed | Verify database username and password |
| IP not allowed | Add the correct public IP to Network Access |
| DNS/SRV error | Check network DNS support and the connection string |
| Connection timeout | Check network rules, firewall and deployment status |
| Authentication works but access is denied | Review the database user's assigned roles |
| Special character in password | Ensure the credential is encoded correctly in the URI |

## 11. Security checklist

- Use a strong database password.
- Grant the minimum permissions required.
- Restrict network access to trusted IP addresses where possible.
- Store the connection string in environment variables or a secret manager.
- Never commit credentials to source control.
- Review Atlas billing and deployment tier before creating resources.
- Rotate credentials if they are exposed.

## 12. Practical exercise

Create a learning project in Atlas.

1. Create a project.
2. Create a database deployment.
3. Create a database user with suitable practice permissions.
4. Add your current public IP to Network Access.
5. Copy the Shell connection string.
6. Connect using `mongosh`.
7. Run a ping command.
8. Create a `training` database and insert a sample document.

## 13. Knowledge check

1. What is MongoDB Atlas?
2. What does a cluster represent in Atlas?
3. Is an Atlas website account the same as a database user?
4. Why does Atlas require network access configuration?
5. Why should credentials not be committed to GitHub?
6. What does `mongodb+srv://` indicate in a connection URI?

## 14. Quick revision

- Atlas is MongoDB's managed cloud database service.
- A project organises Atlas resources.
- A cluster/deployment hosts databases.
- Database users authenticate to the database.
- Network Access controls allowed client IP addresses.
- Use the connection string supplied by Atlas.
- Protect credentials and restrict access.
