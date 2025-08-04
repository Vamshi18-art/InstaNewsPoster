import requests

def post_to_instagram(image_path, caption, ig_access_token, ig_user_id):
    # Step 1: Upload the media (for publicly accessible URLs or pre-uploaded images)
    # Example requires hosting the image or modifying to use Instagram Container Upload
    # For demo, placeholder example code

    upload_url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media"

    files = {'source': open(image_path, 'rb')}
    params = {
        "caption": caption,
        "access_token": ig_access_token
    }

    response = requests.post(upload_url, params=params, files=files)

    # Step 2: Publish the post
    creation_id = response.json().get("id")
    publish_url = f"https://graph.facebook.com/v19.0/{ig_user_id}/media_publish"
    params = {
        "creation_id": creation_id,
        "access_token": ig_access_token
    }

    publish_response = requests.post(publish_url, params=params)
    return publish_response.json()