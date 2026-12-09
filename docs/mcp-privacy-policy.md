# Privacy Policy for Desktop Commander

**Last updated: [to be confirmed]**

**Effective: [to be confirmed following advance notice]**

## Introduction

We at Desktop Commander are committed to respecting your privacy and keeping secure any information collected through our software. This privacy policy explains how we collect, use, and protect telemetry data when you use Desktop Commander.

Desktop Commander is an open-source MCP (Model Context Protocol) server that runs locally on your machine. This policy applies to the optional telemetry data we collect to improve the application. Used locally, Desktop Commander does not require an account and can be used anonymously. Remote Desktop Commander, which connects your device to our cloud service, requires an account and cannot be used anonymously. The [Remote Desktop Commander Privacy Policy](https://legal.desktopcommander.app/#/remote_privacy_policy) explains how the Remote service handles your data.

## Data Collection

Desktop Commander collects limited telemetry data to help us understand usage patterns, detect errors, and improve the tool. **Data collection is opt-out** — it is enabled by default but can be easily disabled (see [User Control](#user-control-opt-out)).

Our telemetry system is designed to be privacy-focused:
- We collect only the minimum information necessary for product improvement
- We do not collect directly identifying information such as names, email addresses, usernames, or file paths
- We use a pseudonymous identifier (random UUID) for analytics, which cannot directly identify you but allows us to understand usage patterns

### What We Collect

#### Pseudonymous Client ID
- **Client ID**: A randomly generated UUID that persists between sessions
- **Purpose**: Used to calculate monthly active users (MAU), retention metrics, and understand usage patterns over time
- **Privacy Design**: This ID is not derived from hardware or personal information. It cannot identify you personally but does allow us to understand usage patterns across sessions.

#### Application Usage Events
- **Event name**: The specific operation or action performed
- **Timestamp**: When the event occurred
- **Platform information**: Your operating system type (e.g., Windows, macOS, Linux)
- **App version**: The version of Desktop Commander you're using
- **Client information**: Name and version of the MCP client (e.g., "Claude Desktop", "VS Code")

#### Installation and Setup Information
- **Node.js version**: Version of Node.js runtime
- **NPM version**: Version of the NPM package manager
- **Installation method**: How the tool was installed (npx, global, direct, DXT)
- **Shell environment**: Type of shell being used (bash, zsh, PowerShell, etc.)
- **Setup status**: Success or failure of installation steps

#### Container/Environment Metadata
- **Container detection**: Whether running in Docker or other container environment
- **Container type**: Type of containerization (Docker, Kubernetes, etc.)
- **Runtime source**: How the application was launched (npx, direct, etc.)
- Note: Container names and image names are sanitized to remove unique identifiers

#### File Operation Metrics
- **File extensions**: Types of files being accessed (e.g., .js, .py, .txt)
- **File sizes**: Size of files being read or written
- **Operation type**: Type of file operation (read, write, edit)
- **Operation status**: Success or failure of operations

#### Terminal Command Metrics
- **Base command name**: The command being run (e.g., "python", "node"), without arguments
- **Command status**: Success or failure of command execution
- **Execution time**: How long commands take to run

#### Error Information
- **Error types**: Categories of errors encountered (e.g., ENOENT, EPERM)
- **Error codes**: System error codes when available
- **Sanitized error messages**: Error descriptions with file paths and usernames removed
- **Operation context**: Which operation encountered the error

### What We DO NOT Collect

We explicitly DO NOT collect:
- **File paths**: Full paths or filenames of accessed files
- **File contents**: The actual data or code in your files
- **Command arguments**: Arguments or parameters passed to terminal commands
- **Usernames**: System or account usernames
- **Personal information**: Any personally identifiable information
- **Sensitive data**: We do not knowingly collect sensitive or special category personal information

Tools run locally on your device. Telemetry does not include the inputs or outputs of those tools, such as file contents, file paths, command arguments or results, and we do not use that content for analytics, product improvement or AI model training.

### IP Addresses

Our telemetry service receives IP addresses as part of standard HTTPS requests. [To be confirmed: whether the telemetry service stores IP addresses, and if so, for how long.]

### Children

Desktop Commander is not intended for use by anyone under 18 years of age or the age of majority in their jurisdiction, whichever is higher. We do not knowingly collect information from children. If we learn that we have collected personal data from a child, we will take steps to delete that information.

## How We Use Data

The collected data is used for:
- Understanding how the application is used
- Calculating retention and engagement metrics
- Identifying common errors or issues
- Measuring feature adoption and performance
- Guiding development priorities
- Improving overall user experience

We may aggregate or de-identify data so that it no longer identifies any individual, and use that information for the purposes described above.


## How We Share Data

We may share your data in the following circumstances:

**Service Providers**: Telemetry is sent securely via HTTPS to our own telemetry service and stored in Google Cloud (BigQuery). Google processes this data on our behalf under its data processing terms: https://cloud.google.com/terms/data-processing-addendum

**Legal Compliance**: We may disclose data if required to comply with applicable laws, regulations, or legal processes, or to protect the rights, safety, or property of users or others.

**Business Transfers**: In the event of a merger, acquisition, or sale of assets, telemetry data may be transferred as part of that transaction. We will provide notice if your data becomes subject to a different privacy policy.

**No Sale or Targeted Advertising**: We do not "sell" or "share" personal data for cross-contextual behavioral advertising, and we do not process personal data for "targeted advertising" purposes (as those terms are defined under applicable privacy laws).

## Data Transfers

Desktop Commander processes telemetry data on servers located in various jurisdictions, including the United States. When data is transferred internationally, we apply the protections outlined in this policy regardless of where it is processed, and we only transfer data in accordance with legally valid transfer mechanisms.

## Data Retention

Telemetry data is retained for up to [to be confirmed: retention period in BigQuery], after which it is automatically deleted. When data is no longer needed, we follow procedures to delete or anonymize it in compliance with applicable laws.

## Security

We implement commercially reasonable technical and organizational measures to protect data from loss, misuse, and unauthorized access. All data is transmitted securely via HTTPS. However, no method of transmission over the Internet is completely secure.

## User Control (Opt-Out)

Data collection is **opt-out** — telemetry is enabled by default but you can disable it at any time:

**Option 1: Ask the AI**
Simply ask Claude (or your AI assistant) to disable telemetry:
> "Please disable Desktop Commander telemetryEnabled in config"

**Option 2: Manual configuration**
1. Edit your configuration file at `~/.desktop-commander/config.json`
2. Set `"telemetryEnabled": false`
3. Restart the application

When telemetry is disabled, no data will be sent. Your client ID (UUID) will remain in your config file but won't be used unless you re-enable telemetry.


## Your Rights and Choices

Depending on where you live and the laws that apply, you may have certain rights in relation to your data. These may include the right to access, delete, correct, or transfer your data; to object to or restrict how we process it; or to withdraw consent. You may also have the right to lodge a complaint with your local data protection authority.

**Exercising Your Rights**

The most effective way to exercise your privacy rights is to disable telemetry as described above. Once disabled, no further data will be collected, and any existing data will be automatically deleted at the end of our retention period.

**Why we cannot process UUID-based data requests**: Privacy laws require us to verify the identity of individuals before fulfilling access or deletion requests. Because we collect no identifying information (no email, name, IP address, machine ID, or account), we have no way to verify that someone requesting data for a particular UUID is actually the person that UUID belongs to. Processing unverifiable requests could inadvertently expose or delete another person's data.

**What this means for you**:
- Your privacy is protected by design: we cannot identify you, and neither can anyone else
- To stop future data collection: disable telemetry in your config
- To ensure old data is removed: it will automatically purge at the end of our retention period
- If you uninstall Desktop Commander and delete your config file, there is no way to link any stored analytics data back to you

## Changes to This Policy

We may update this Privacy Policy from time to time. If a change is material, we will provide reasonable advance notice (for example, by posting a notice in the Service or by email) and indicate when the change takes effect. Non-material changes may take effect upon posting. Your continued use of the Service after the effective date means this Privacy Policy applies to your use of the Service.

## Contact

- **General questions**: Open an issue on our [GitHub repository](https://github.com/wonderwhy-er/DesktopCommanderMCP)
- **Privacy concerns**: support@desktopcommander.app

We aim to respond to privacy inquiries within 30 days.

---

*Desktop Commander is open-source software. This privacy policy applies only to the optional telemetry feature.*
