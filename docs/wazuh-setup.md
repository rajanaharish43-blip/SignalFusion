# Wazuh Integration Setup

SignalFusion integrates with Wazuh directly using Wazuh's native **Custom Integrations** capability. By configuring an integration in Wazuh, every time Wazuh triggers a security alert, it will instantly push the alert payload to SignalFusion's webhook endpoint for normalization and fusion.

## Prerequisites

1. SignalFusion must be behind an HTTPS reverse proxy reachable from the Wazuh Manager. Do not expose the backend directly to the network.
2. Wazuh Manager must be version 4.x or higher.
3. Configure `WAZUH_WEBHOOK_TOKEN` on the SignalFusion backend to a random secret of at least 32 characters. Restrict the reverse-proxy route to the Wazuh Manager's source IP.

## Configuration Steps

### 1. Edit the Wazuh Manager Configuration
On your Wazuh Manager server, open the main configuration file, typically located at `/var/ossec/etc/ossec.conf`.

### 2. Add the SignalFusion Integration
Scroll to the `<ossec_config>` section and add the following `<integration>` block. Replace `<SIGNALFUSION_HOST>` with the hostname of your HTTPS reverse proxy. The proxy must present a certificate trusted by the Wazuh Manager.

```xml
  <integration>
    <name>custom-webhook</name>
    <hook_url>https://<SIGNALFUSION_HOST>/alerts/wazuh</hook_url>
    <level>5</level>
    <alert_format>json</alert_format>
  </integration>
```

The built-in Wazuh webhook sends the JSON payload without a bearer token. Configure the HTTPS reverse proxy to allow only the Wazuh Manager source IP and inject the backend's `WAZUH_WEBHOOK_TOKEN` as a bearer token. For example, inside an existing TLS-enabled NGINX virtual host:

```nginx
location = /alerts/wazuh {
    allow <WAZUH_MANAGER_IP>;
    deny all;
    proxy_pass http://127.0.0.1:8000/alerts/wazuh;
    proxy_set_header Authorization "Bearer <WAZUH_WEBHOOK_TOKEN>";
}
```

Replace both placeholders with deployment values. Keep the token in the proxy's secret-management mechanism; do not commit it to source control. The proxy-to-backend connection should remain on the host's loopback interface.

**Configuration Details:**
- `<name>`: Setting this to `custom-webhook` tells Wazuh to just POST the raw JSON.
- `<hook_url>`: The HTTPS reverse-proxy endpoint for the SignalFusion collector.
- `<level>`: (Optional) The minimum severity level (1-15) of alerts to send to SignalFusion. We recommend setting this to 5 or higher to avoid fusing low-level noise.
- `<alert_format>`: Must be `json`.

### 3. Restart the Wazuh Manager
To apply the changes, restart the Wazuh Manager service:

```bash
systemctl restart wazuh-manager
```

## How to Test
You can generate a test alert on an endpoint running the Wazuh Agent (for example, by attempting several failed SSH logins).

In the SignalFusion React Dashboard, you will automatically see the alert ingested, correlated, and if it matches an ongoing incident, it will be fused!

## Advanced Filtering (Optional)
If you only want to send specific rule IDs or groups to SignalFusion, you can use `<rule_id>` or `<group>` tags in the integration block:

```xml
  <integration>
    <name>custom-webhook</name>
    <hook_url>https://<SIGNALFUSION_HOST>/alerts/wazuh</hook_url>
    <group>authentication_failed,syscheck</group>
    <alert_format>json</alert_format>
  </integration>
```

The dashboard API uses a separate `SIGNALFUSION_API_TOKEN`. Send it as `Authorization: Bearer <token>` for direct API access; the dashboard prompts for this token and stores it only for the current browser session.
