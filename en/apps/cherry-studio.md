# Cherry Studio - Desktop AI Client

> Cherry Studio Tutorial — Connecting the desktop AI client to TokenHub, one-click API Key entry. Built-in 30+ professional AI assistants, covering various work scenarios.

> [!NOTE]
> **Chat Settings Options**
>
> In the TokenHub
> console's System Settings -> Chat Settings, you can add the following quick options for one-click filling into
> Cherry Studio on the token management page:

    ```json
    { "Cherry Studio": "cherrystudio://providers/api-keys?v=1&data={cherryConfig}" }
    ```

> [!NOTE]
> 🍒 Cherry Studio is a powerful desktop AI client designed for professional users, integrating 30+
> industry-specific intelligent assistants to meet the needs of various work scenarios and significantly improve work efficiency.

- Official Website: [https://cherry-ai.com](https://cherry-ai.com/)
- Download Link: [https://cherry-ai.com/download](https://cherry-ai.com/download)
- Official Documentation: [https://docs.cherry-ai.com](https://docs.cherry-ai.com)

## TokenHub Integration Method

### Parameter Configuration

Provider Type: Types supported by TokenHub
API Key: Obtained from TokenHub
API Address: the TokenHub site root, for example `https://<your-tokenhub-domain>`, without `/v1`

Please use your self-deployed TokenHub, or ensure that the service provider has a TokenHub service with legal upstream authorization and compliance obligations. Do not integrate API addresses or keys from unknown sources into a production environment.

### Graphical Guide

1. Copy API key in TokenHub
   ![Copy API Key](../../assets/cherry_studio/copy_api_key.png)

2. Add Provider
   ![Add Provider](../../assets/cherry_studio/add_provider.png)

3. Add Model
   ![Add Model](../../assets/cherry_studio/add_models.png)

4. Return to Chat Page
   ![Switch to Chat Page](../../assets/cherry_studio/back_to_chat.png)

5. Switch TokenHub Model
   ![Switch Model](../../assets/cherry_studio/switch_model.png)

## Drawing in Cherry Studio

1. First, add models that support drawing
   ![Drawing Models](../../assets/cherry_studio/add_paint_models.png)

2. Draw
   ![Draw](../../assets/cherry_studio/paint.png)
