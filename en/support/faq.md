# FAQ

## 💰 Quota-Related Issues

  
<details>
<summary>What is quota? How is it calculated?</summary>

    The quota calculation formula is as follows:

    ```
    Quota = Group Ratio * Model Ratio * (Prompt Token Count + Completion Token Count * Completion Ratio)
    ```

    **Completion Ratio Explanation:**
    - GPT3.5: Fixed at 1.33
    - GPT4: Fixed at 2 (consistent with official)

    **Notes:**
    - In non-streaming mode, the official API returns the total tokens consumed, but the consumption ratios for prompt and completion are different.
    - The default ratio of New API is consistent with the official ratio and has been adjusted.
  

</details>

  
<details>
<summary>Why does it prompt insufficient quota when the account quota is sufficient?</summary>

    This is because token quota and account quota are separate:

    - Token quota is only used to set the maximum usage limit.
    - Users can freely set the token quota.
    - Please check if your token quota is sufficient.
  

</details>

## 🔧 Channel Configuration Issues

  
<details>
<summary>What are Weight and Priority in Channels?</summary>

    Weight and Priority are two important parameters that control the order and distribution of channel usage:

    - **Priority**: A larger number indicates higher priority; channels with higher priority will be used first.
    - **Weight**: Among channels with the same priority, requests are distributed according to the weight ratio.

    **For example:**
    - Channels with priority 2 will be used before channels with priority 1.
    - For two channels with the same priority 1, if the weight ratio is 2:1, requests will be distributed in a 2:1 ratio.
  

</details>

  
<details>
<summary>Prompt: No available channels?</summary>

    Please check the following settings:

    1. User Group Settings
    2. Channel Group Settings
    3. Channel Model Settings
  

</details>

  
<details>
<summary>Channel test error: invalid character '<' looking for beginning of value</summary>

    This error indicates that the return value is not valid JSON, but an HTML page.

    The most likely reason is: Your deployment site's IP or proxy node has been blocked by CloudFlare.
  

</details>

  
<details>
<summary>Channel test error: Ratio or price not configured, please contact the administrator to set it.</summary>

    Please check if the ratio or price has been configured in "System Settings - Operation Settings - Model Ratio Settings".

    Or enable "Self-use Mode" in "System Settings - Operation Settings".
  

</details>

## 🌐 Deployment and Connection Issues

  
<details>
<summary>ChatGPT Next Web error: Failed to fetch</summary>

    Please check the following:

    1. Do not set `BASE_URL` during deployment.
    2. Confirm that the API address and API Key are filled in correctly.
    3. Check if HTTPS is enabled (browsers will block HTTP requests under HTTPS domains).
  

</details>

  
<details>
<summary>Error: Current group load is saturated, please try again later.</summary>

    This indicates that an upstream channel encountered a 429 error (Too Many Requests).
  

</details>

## 📦 Database and Upgrade Issues

  
<details>
<summary>Will my data be lost after upgrading?</summary>

    It varies depending on the database type:

    - **MySQL**: Data will not be lost.
    - **SQLite**: You need to mount a volume according to the deployment command to persist the `one-api.db` database file, otherwise data will be lost after the container restarts.
  

</details>

  
<details>
<summary>Does the database need to be changed before upgrading?</summary>

    Generally, no. The system will automatically adjust during initialization.

    If special handling is required, it will be explained in the update log and corresponding scripts will be provided.
  

</details>

  
<details>
<summary>Error after manually modifying the database: Database consistency has been corrupted, please contact the administrator?</summary>

    This error indicates that invalid channel ID records were detected in the `ability` table. Common reasons:

    - Invalid channels in the `ability` table were not cleaned up synchronously when deleting `channel` table records.
    - Each model supported by a channel needs to have a corresponding record in the `ability` table.
  

</details>

## ❓ Can't find your question?

If your question is not answered here, you are welcome to:

1. Check the [Installation and Deployment Documentation](../installation/README.md)
2. [Submit an issue on GitHub](feedback-issues.md)
3. Join the [Discord community to discuss questions and ask for help](community-interaction.md)
