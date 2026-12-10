# Privacy Policy for Remote Desktop Commander

**Last updated: December 10, 2026**

**Effective: December 10, 2026 for new users and December 24, 2026 for existing users**

## Introduction

We at Desktop Commander are committed to respecting your privacy and keeping secure any information collected through our service. This privacy policy explains how we collect, use, and protect your data when you use Remote Desktop Commander ("the Service").

Remote Desktop Commander is a cloud-based service that enables remote device execution through authenticated connections. This policy applies to all data collected through the Service, including our web application, API, and connected devices.

## Data Collection

### Account Information

When you create an account, we collect:

- **Email address**: Required for account creation and communication
- **Name and profile picture**: If you sign in with Google OAuth
- **Password**: If you use email/password authentication (stored as a secure hash)

### Authentication and Session Data

We collect data necessary to authenticate you and maintain secure sessions:

- **Session identifiers**: Random UUIDs used to manage your login sessions
- **OAuth tokens**: Access and refresh tokens for authentication (stored server-side only)
- **IP address**: Collected during authentication for security purposes
- **User agent**: Browser/client information for session management
- **Authentication timestamps**: When you signed in, last activity time

### Device Information

When you connect devices to the Service:

- **Device name**: A name you provide or we generate to identify your device
- **Device capabilities**: What tools/features your device supports
- **Device status**: Online/offline status and last seen timestamp
- **Device authentication tokens**: Secure tokens for device authorization

### Device Execution Data

When a tool performs an operation on your connected device, such as reading or editing a file or executing a command, we may temporarily process its inputs and outputs to execute your request, synchronize between your systems and deliver the results to your AI client. This may include file paths, file contents, commands, command arguments and execution results.

Any temporary service-side copies of these inputs and outputs are automatically deleted once no longer necessary for those purposes (typically seconds to minutes, including when a result must be held for later retrieval). We do not retain, analyze or use this content for any other purpose, including analytics, product improvement or AI model training.

### Usage and Operational Analytics

We collect operational metadata to understand how our tools are used and how reliably they work, including tool names, usage frequency, timestamps, duration, execution status, timeout settings, success or failure, error categories, sanitized error messages, device and AI client information, and account or pseudonymous identifiers. We use this information for security, reliability, quality improvement and customer support, without retaining private device-execution content.

### Service Interaction and Diagnostic Data

Some Remote Desktop Commander tools interact with our own services rather than performing operations on your connected devices. Examples include Help Center search, support outcome reporting, device management and tool-call reviews. To provide and improve these services, we may retain and analyze relevant diagnostic information, including:

- Help Center search queries, articles accessed, descriptions of support issues and resolutions, and reported outcomes.
- Tool-call review summaries, reported blocking reasons, sanitized AI client error messages, reviewed tool names and review decisions.
- Interaction timestamps, case or review identifiers, account identifiers and AI client information used to correlate related events.

We use this information to improve support, security, service reliability, product quality and compatibility with AI clients. We minimize and sanitize diagnostic text before retention to exclude credentials, private file paths, file contents, commands, command arguments, execution results and unnecessary personal information. The protection of private device-execution content applies even if it is included in a service-tool request; in particular, we do not retain the original arguments or results of a reviewed device operation for analytics.

### Product Analytics

We use PostHog and our own analytics pipeline hosted on Google Cloud (BigQuery) to understand how the Service is used. We retain analytics over time to compare usage patterns and service quality across periods, identify trends, and evaluate the impact of product improvements. PostHog collects the following information; our own pipeline also processes usage metadata and service diagnostics described above:

**Automatically captured:**
- Page views and navigation patterns
- Click events on buttons and interactive elements
- Page leave events
- Browser and device type

**Manually tracked events:**
- Authentication events (sign-in, sign-up, sign-out)
- Device management actions (verification, revocation)
- OAuth flow completion
- Error occurrences

**What we track with events:**
- User ID and email (for identified users)
- Device counts and status
- Success/failure states
- Error messages (sanitized)

**Privacy-focused configuration:**
- Person profiles are created only for authenticated users (`identified_only`)
- Session recording is **disabled**
- Do Not Track (DNT) browser setting is respected
- Data is stored in PostHog's EU region

### Advertising Measurement (OpenAI Ads)

We may use OpenAI Ads conversion measurement to understand whether people who interact with Desktop Commander advertising later create an account, connect a device, or begin using the Service. Server-side conversion events are reported only when an OpenAI advertising attribution identifier (`oppref`) is available from a marketing-consented advertising journey.

Depending on the advertising journey, your applicable privacy choices, and the information available to us, conversion events sent to OpenAI may include:

- **Conversion event and timestamp**: For example, account registration, first verified device, or first tool use
- **Advertising attribution identifier**: The OpenAI ad click or reference identifier (`oppref`) used to associate the conversion with the advertising journey
- **Pseudonymous account identifier**: A SHA-256 hash of our internal Desktop Commander user ID
- **Hashed email for matching**: Where separately enabled and legally permitted, a SHA-256 hash of an email address provided directly to Desktop Commander may be used to improve conversion matching

We do **not** send raw email addresses through the OpenAI Ads conversion interface. We also do **not** send tool names, tool arguments, tool results, prompts, commands, file contents, file paths, or other contents of your connected device as advertising conversion data.

We do **not** use Google OAuth profile data, including a Google-provided email address, for OpenAI Ads conversion matching.

OpenAI uses conversion data to provide advertising measurement and attribution. Except where restricted processing applies, Desktop Commander and OpenAI may each act as independent controllers for personal data processed through OpenAI's advertising tools. See [OpenAI's Privacy Policy](https://openai.com/policies/privacy-policy/) and [Ad Tools Data Processing Addendum](https://openai.com/policies/ad-tools-dpa/).

Where applicable law requires consent for advertising measurement, we use these technologies only after the required consent and stop making affected personal data available for this purpose when that consent is withdrawn or an applicable opt-out or objection must be honored.

### Advertising Measurement (Google Ads and Microsoft Advertising)

We may also use Google Ads and Microsoft Advertising conversion measurement for the same purpose. Server-side conversion events are reported only when a Google or Microsoft advertising click identifier is available from a marketing-consented advertising journey, stored in the first-party `dc_adclick` cookie described in our [Cookie Policy](https://legal.desktopcommander.app/#/cookie_policy).

Conversion events sent to Google or Microsoft may include:

- **Conversion event and timestamp**: For example, account registration, first verified device, first tool use, or first paid subscription
- **Advertising click identifier**: The Google (`gclid`, `gbraid` or `wbraid`) or Microsoft (`msclkid`) click identifier
- **Pseudonymous event identifier**: A SHA-256 hash derived from our internal Desktop Commander user ID, used to avoid duplicate reports
- **Conversion value**: For a paid subscription, its amount and currency

We do **not** send email addresses, or hashes of them, to Google or Microsoft for advertising measurement. As with OpenAI Ads, we do **not** send tool names, tool arguments, tool results, prompts, commands, file contents, file paths, or other contents of your connected device as advertising conversion data.

Google and Microsoft use conversion data to provide advertising measurement and attribution. Except where restricted processing applies, Desktop Commander and Google or Microsoft may each act as independent controllers for this data. See [Google's Privacy Policy](https://policies.google.com/privacy) and the [Microsoft Privacy Statement](https://privacy.microsoft.com/privacystatement). The consent and opt-out rules described above for OpenAI Ads apply in the same way.

### Error Tracking (Sentry)

We use Sentry to monitor and fix errors in both client and server applications:

**Client-side (browser):**
- JavaScript errors and exceptions
- Error stack traces
- Browser and device information
- Page URL where error occurred
- User ID (for authenticated users)

**Server-side:**
- Application errors and exceptions
- Request context (URL, method, IP address)
- User ID (if authenticated)
- Performance traces

**Privacy measures:**
- Session replay is configured with `maskAllText: true` and `blockAllMedia: true`

## Google User Data

If you sign in to the Service using your Google account, the following applies to your Google user data:

### Data Accessed

When you authenticate with Google, we request access to the following scopes:
- **email**: Your Google account email address
- **profile**: Your name and profile picture
- **openid**: Basic authentication identifier

We do **not** request access to Gmail, Google Drive, Google Calendar, or any other Google services beyond basic profile information.

### How We Use Google Data

We use your Google user data solely for the following purposes:
- **Account Creation and Authentication**: To create your Remote Desktop Commander account and verify your identity when you sign in
- **User Profile**: To display your name and profile picture within the Service
- **Account Communication**: To send you service-related emails (security alerts, account notifications) to your Google email address

We do **not** use your Google data for:
- Advertising or marketing to third parties
- Training AI models
- Any purpose unrelated to providing the Service

### Google Data Sharing

Your Google user data is shared only with:
- **Supabase**: Our authentication and database provider, which stores your account information securely
- **Sentry**: Our error monitoring service, which may receive your email for error tracking (with masking enabled)

We do **not** sell, rent, or share your Google user data with advertisers, data brokers, or any other third parties for their own purposes.

### Google Data Storage and Protection

Your Google user data is:
- Stored in Supabase's secure infrastructure (AWS, EU region)
- Protected by industry-standard encryption in transit (TLS) and at rest
- Accessible only to authorized personnel for support and security purposes
- Subject to Supabase's security practices and certifications

### Google Data Retention and Deletion

- **Retention**: Your Google user data is retained for as long as your account remains active
- **Account Deletion**: You may request deletion of your account and all associated data by contacting support@desktopcommander.app or through your account settings
- **Deletion Timeline**: Upon receiving a deletion request, we will delete your Google user data within 30 days, except where retention is required by law
- **Revoke Access**: You can revoke Desktop Commander's access to your Google account at any time through your [Google Account Security Settings](https://myaccount.google.com/permissions)

### Additional Google Data Restrictions

Notwithstanding anything else in this Privacy Policy:
- (a) The Service will not access your Gmail messages or any Google service data beyond basic profile information.
- (b) The Service will not use Google data for serving advertisements.
- (c) The Service will not allow humans to read Google data unless necessary for security purposes (such as investigating abuse), to comply with applicable law, or for the Service's internal operations.

## Third-Party Services

We use the following third-party services to provide and improve the Service:

| Service | Purpose | Data Shared | Privacy Policy |
|---------|---------|-------------|----------------|
| **Supabase** | Database, authentication, real-time communication | Account data, device data, temporarily processed device execution data | [supabase.com/privacy](https://supabase.com/privacy) |
| **PostHog** | Product analytics | Usage events, user identifiers, page views | [posthog.com/privacy](https://posthog.com/privacy) |
| **Google Cloud (BigQuery)** | Hosting and processing our product analytics | Usage and operational metadata, account identifiers and service diagnostics described above | [cloud.google.com/terms/data-processing-addendum](https://cloud.google.com/terms/data-processing-addendum) |
| **Sentry** | Error monitoring | Error reports, stack traces, user context | [sentry.io/privacy](https://sentry.io/privacy) |
| **OpenAI** | Advertising measurement and conversion attribution | Conversion events, pseudonymous hashed account identifiers, advertising attribution identifiers, and where enabled and permitted, hashed matching data | [openai.com/policies/privacy-policy](https://openai.com/policies/privacy-policy/) |
| **Google** | OAuth authentication (optional) | Email, name, profile picture (if you choose Google sign-in) | [policies.google.com/privacy](https://policies.google.com/privacy) |
| **Google (Google Ads)** | Advertising measurement and conversion attribution | Conversion events, advertising click identifiers, pseudonymous event identifiers, conversion values | [policies.google.com/privacy](https://policies.google.com/privacy) |
| **Microsoft (Microsoft Advertising)** | Advertising measurement and conversion attribution | Conversion events, advertising click identifiers, pseudonymous event identifiers, conversion values | [privacy.microsoft.com/privacystatement](https://privacy.microsoft.com/privacystatement) |

## How We Use Your Data

We use your data for the following purposes:

**Service delivery:**
- Authenticate you and manage your sessions
- Connect and manage your devices
- Execute remote tools on your behalf
- Provide real-time status updates
- Provide Help Center, support and tool-call review features

**Service improvement:**
- Understand usage patterns, compare product usage and service quality across periods, and identify trends
- Analyze service interaction and diagnostic data to improve support, tool-call reviews and compatibility with AI clients
- Identify and fix bugs and errors
- Measure feature adoption
- Guide development priorities

**Security:**
- Detect and prevent unauthorized access
- Audit security-relevant events
- Protect against abuse

**Advertising measurement:**
- Measure whether advertising leads to account registration, device setup, product use, or a paid subscription
- Attribute eligible conversions to advertising campaigns

**Communication:**
- Send service-related announcements
- Respond to support requests

## Marketing Communications

If you opt in during sign-up, we may send you:
- Product updates and new feature announcements
- Tips and best practices for using Remote Desktop Commander
- News about related Desktop Commander products

**Your choices:**
- Marketing emails are **opt-in only** - we will not send them unless you check the box during sign-up
- Every marketing email includes an unsubscribe link
- You can withdraw consent at any time by:
  - Clicking "Unsubscribe" in any marketing email
  - Contacting us at support@desktopcommander.app
- Unsubscribing from marketing does not affect service-related emails (security alerts, account notifications)

We do **not** share your raw email address with third parties for their marketing purposes. Where advertising measurement is enabled and legally permitted, we may share a one-way hash of an email address provided directly to Desktop Commander for conversion matching, as described in **Advertising Measurement (OpenAI Ads)** above.

## Data Retention

| Data Type | Retention Period |
|-----------|------------------|
| Account data | Until you delete your account |
| Session data | 30 days after last activity, or until you sign out |
| Device data | Until device is revoked or account deleted; offline devices deleted after 24 hours |
| Device execution inputs and outputs | Automatically deleted once no longer needed to execute the request and deliver results |
| Analytics data (PostHog) | 12 months |
| First-party analytics and service diagnostics (BigQuery) | Up to 12 months, to measure and compare product usage, service quality and usage trends over time |
| Advertising measurement data | Until account deletion or earlier when no longer needed for attribution, deduplication, or legal compliance |
| Error data (Sentry) | 90 days |

## Data Security

We implement the following security measures:

- **Encryption in transit**: All data is transmitted over HTTPS/TLS
- **Secure token storage**: Refresh tokens are stored server-side only, never exposed to browsers
- **Row-Level Security**: Database access is restricted to your own data via Supabase RLS policies
- **Session management**: HTTP-only cookies, secure flags in production
- **OAuth 2.0 with PKCE**: Industry-standard secure authentication
- **Password hashing**: Passwords are hashed using secure algorithms (handled by Supabase Auth)

## Your Rights and Choices

### Access Your Data

You can view your account information, connected devices, and active sessions through the Service interface.

### Delete Your Data

- **Delete a device**: Revoke individual devices from your account dashboard
- **Delete your account**: Contact us at support@desktopcommander.app to request full account deletion
- **Clear session data**: Sign out to clear your active sessions

### Opt-Out of Analytics

- **PostHog**: Enable "Do Not Track" in your browser settings
- **First-party analytics and service diagnostics**: Remote Desktop Commander requires an account and cannot be used anonymously, so this data is linked to your account. This processing is based on our legitimate interests, and you may object to it as provided by applicable law. See **Contact Us** below to exercise this right. When you object, we will stop the processing unless we have compelling legitimate grounds to continue, such as keeping the Service secure.
- **Sentry**: Error tracking cannot be disabled individually, but session replay is already disabled

### Advertising Measurement Choices

- You can manage marketing and advertising measurement cookies through **Cookie Settings** on our website.
- Where applicable law gives you a right to withdraw consent, opt out, or object to this processing, we will honor that choice and stop sending affected personal data to OpenAI, Google or Microsoft where required.
- You can also contact support@desktopcommander.app to exercise applicable privacy rights.

### Export Your Data

Contact us at support@desktopcommander.app to request an export of your data.

## Data Transfers

The Service is operated from servers that may be located in the United States and European Union. When you use the Service from other regions, your data may be transferred internationally. We ensure appropriate safeguards are in place for such transfers, including:

- Supabase: Data stored in the EU
- PostHog: Data stored in EU region (eu.i.posthog.com)
- Google Cloud (BigQuery): Processing subject to Google Cloud data processing terms and applicable international transfer safeguards
- Sentry: Standard Contractual Clauses for international transfers
- OpenAI: Conversion data is handled under OpenAI's Ad Tools terms and data protection commitments, including applicable international transfer safeguards
- Google and Microsoft: Conversion data is handled under their advertising terms and data protection commitments, including applicable international transfer safeguards

## Children

The Service is not intended for use by anyone under 18 years of age or the age of majority in their jurisdiction, whichever is higher. We do not knowingly collect personal information from children. If we learn that we have collected personal data from a child, we will take steps to delete that information.

## Changes to This Policy

We may update this Privacy Policy from time to time. If a change is material, we will provide reasonable advance notice (for example, by posting a notice in the Service or by email) and indicate when the change takes effect. Non-material changes may take effect upon posting. Your continued use of the Service after the effective date means this Privacy Policy applies to your use of the Service.

## Contact Us

For privacy-related questions or to exercise your rights:

- **Email**: support@desktopcommander.app
- **General questions**: Open an issue on our [GitHub issue tracker](https://github.com/desktop-commander/remote-desktop-commander/issues)

We aim to respond to privacy inquiries within 30 days.

## Legal Bases for Processing (EEA, UK, and Switzerland)

If you are located in the European Economic Area, United Kingdom, or Switzerland, we process your personal information under the following legal bases:

- **Performance of a Contract**: To provide the Service, manage your account, and execute remote tools
- **Legitimate Interests**: To improve and secure the Service, measure product usage and quality over time, analyze service interaction and diagnostic data for reliability and customer support, and communicate with you, where these interests are not overridden by your rights and interests
- **Consent**: Where required by law, such as for certain types of marketing and advertising measurement
- **Legal Obligations**: To comply with applicable laws and regulations

You have the right to lodge a complaint with your local data protection authority if you believe we have violated your data protection rights.

## Local MCP Server

To use Remote Desktop Commander, you install the Desktop Commander MCP server locally on your device. The local MCP server has its own telemetry and data collection practices, which are covered by a separate privacy policy.

**See**: [Desktop Commander MCP Privacy Policy](https://legal.desktopcommander.app/#/privacy_desktop_commander_mcp)

The local MCP server collects anonymized telemetry data (opt-out available) to help improve the software, including usage events, platform information, and error reports. This data collection is separate from the Remote service and can be disabled independently.

---

*This privacy policy applies to Remote Desktop Commander. For the Desktop Commander MCP server (local installation), see the [Desktop Commander MCP Privacy Policy](https://legal.desktopcommander.app/#/privacy_desktop_commander_mcp).*
