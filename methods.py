import requests
import time
import logging

time_wait = 1/3

api_url = "https://api.vk.ru/method/"

def api_request(method, data):
    response = requests.post(f"{api_url}{method}", data=data)
    return response.json()


def make_request(method, data, method_offset, token, v):
    data = dict(data)
    data.update({"access_token": token, "v": v})
    offset = 0
    requests_all = []
    while True:
        request = api_request(method, data)
        logging.info(f"Received {method} request. Offset: {offset}")
        logging.debug(request)
        items = request.get("response", {}).get("items", [])
        if not items:
            logging.info(f"{method} parsing ended")
            time.sleep(time_wait)
            break
        requests_all.extend(items)
        if method_offset == 0:
            break
        offset += method_offset
        data["offset"] = offset
        time.sleep(time_wait)
    return requests_all


def get_numeric_id(id, token, v):
    if id.lstrip("-").isnumeric() and int(id) != 0:
        return int(id)

    request = api_request("utils.resolveScreenName", {
        "screen_name": id,
        "access_token": token,
        "v": v,
    })
    if "error" in request:
        raise RuntimeError(request["error"].get("error_msg", "VK API error"))
    response = request.get("response", {})
    object_id = response.get("object_id")
    if response.get("type") == "group":
        return -int(object_id)
    if response.get("type") == "user":
        return int(object_id)
    raise RuntimeError(f"Could not resolve VK page: {id}")


def get_comments(method, data, token, v):
    offset = 0
    comments = []
    while True:
        request_data = dict(data)
        request_data.update({
            "offset": offset,
            "count": 100,
            "access_token": token,
            "v": v,
        })
        request = api_request(method, request_data)
        items = request.get("response", {}).get("items", [])
        if not items:
            break
        comments.extend(items)
        offset += 100
        time.sleep(time_wait)
    return comments


def docs_get(id, token, v):
    data = {"count": 2000,
            "offset": 0,
            "owner_id": id,
            "return_tags": 1}
    return make_request("docs.get", data, 2000, token, v)


def friends_get(id, token, v):
    data = {"user_id": id,
            "order": "name",
            "count": 5000,
            "offset": 0,
            "fields": "uid,first_name,last_name,deactivated,verified,sex,bdate,city,country,home_town,photo_max,"
                      "photo_max_orig,online,lists,can_see_all_posts,can_see_audio,can_write_private_message,timezone,"
                      "domain,has_mobile,contacts,site,education,universities,schools,status,last_seen,screen_name,"
                      "followers_count,counters,occupation,nickname,relatives,relation,personal,connections,exports,"
                      "wall_comments,activities,interests,music,movies,tv,books,games,about,quotes,can_post"}
    return make_request("friends.get", data, 5000, token, v)


def gifts_get(id, token, v):
    data = {"user_id": id,
            "count": 1000,
            "offset": 0}
    return make_request("gifts.get", data, 1000, token, v)


def notes_get(id, token, v):
    offset = 0
    requests_all = []
    while True:
        request = requests.post(f"{api_url}notes.get", data={
            "user_id": id,
            "offset": offset,
            "count": 100,
            "access_token": token,
            "v": v}).json()
        logging.info(f"Received notes.get request. Offset: {offset}")
        logging.debug(request)
        if "response" in request and len(request["response"]["items"]) > 0:
            for item in request["response"]["items"]:
                if item["comments"] > 0 and item["owner_id"] == int(id):
                    comment_offset = 0
                    request_all_comments = []
                    while True:
                        comment_request = requests.post(f"{api_url}notes.getComments", data={
                            "owner_id": id,
                            "note_id": item["id"],
                            "offset": comment_offset,
                            "count": 100,
                            "access_token": token,
                            "v": v}).json()
                        if "response" in comment_request and len(comment_request["response"]["items"]) > 0:
                            request_all_comments.extend(iter(comment_request["response"]["items"]))
                            logging.debug(comment_request["response"]["items"])
                            comment_offset += 100
                            time.sleep(time_wait)
                        else:
                            time.sleep(time_wait)
                            break
                    item["comments_user"] = []
                    item["comments_user"].append(request_all_comments)
                    logging.info(f"comments for {item['id']} are parsed")
                else:
                    logging.info(f"comments for {item['id']} are empty. passing this item...")
            requests_all.extend(iter(request["response"]["items"]))
            offset += 200
            time.sleep(time_wait)
        else:
            logging.info(f"wall_get parsing ended")
            time.sleep(time_wait)
            break
    return requests_all


def photos_get_all(id, token, v):
    offset = 0
    requests_all = []
    while True:
        request = requests.post(f"{api_url}photos.getAll", data={
            "owner_id": id,
            "extended": 1,
            "offset": 0,
            "count": 200,
            "photo_sizes": 1,
            "no_service_albums": 0,
            "access_token": token,
            "v": v}).json()

        logging.info(f"Received photos.getAll request. Offset: {offset}")
        logging.debug(request)

        if "response" in request and len(request["response"]["items"]) > 0:
            for item in request["response"]["items"]:
                if item["comments"]["count"] > 0:
                    comment_offset = 0
                    request_all_comments = []
                    while True:
                        comment_request = requests.post(f"{api_url}photo.getComments", data={
                            "owner_id": id,
                            "photo_id": item["id"],
                            "offset": comment_offset,
                            "count": 100,
                            "access_token": token,
                            "v": v}).json()
                        if "response" in comment_request and len(comment_request["response"]["items"]) > 0:
                            request_all_comments.extend(iter(comment_request["response"]["items"]))
                            logging.debug(comment_request["response"]["items"])
                            comment_offset += 100
                            time.sleep(time_wait)
                        else:
                            time.sleep(time_wait)
                            break
                    item["comments_user"] = []
                    item["comments_user"].append(request_all_comments)
                    logging.info(f"comments for {item['id']} are parsed")
                else:
                    logging.info(f"comments for {item['id']} are empty. passing this item...")
            requests_all.extend(iter(request["response"]["items"]))
            offset += 200
            time.sleep(time_wait)
        else:
            logging.info(f"photos_get parsing ended")
            time.sleep(time_wait)
            break
    return requests_all


def stories_get(id, token, v):
    data = {"owner_id": id,
            "extended": 1}
    return make_request("stories.get", data, 0, token, v)


def users_get(id, token, v):
    request = requests.post(f"{api_url}users.get", data={
        "user_ids": id,
        "fields": "uid,first_name,last_name,deactivated,verified,sex,bdate,city,country,home_town,photo_max,"
                  "photo_max_orig,online,lists,domain,has_mobile,can_write_private_message,timezone,screen_name,"
                  "contacts,site,education,universities,schools,status,last_seen,followers_count,counters,occupation,"
                  "nickname,relatives,relation,personal,connections,exports,wall_comments,activities,interests,music,"
                  "movies,tv,books,games,about,quotes,can_post,can_see_all_posts,can_see_audio",
        "access_token": token,
        "v": v}).json()
    logging.debug(request)
    logging.info("got users_get/profile request")
    if "response" in request:
        time.sleep(time_wait)
        return request["response"]


def videos_get(id, token, v):
    offset = 0
    requests_all = []
    while True:
        request = requests.post(f"{api_url}video.get", data={
            "owner_id": id,
            "offset": offset,
            "count": 200,
            "extended": 1,
            "access_token": token,
            "v": v}).json()
        logging.info(f"Received video.get request. Offset: {offset}")
        logging.debug(request)
        if "response" in request and len(request["response"]["items"]) > 0:
            for item in request["response"]["items"]:
                if item["comments"] > 0 and item["owner_id"] == int(id):
                    comment_offset = 0
                    request_all_comments = []
                    while True:
                        comment_request = requests.post(f"{api_url}video.getComments", data={
                            "owner_id": id,
                            "video_id": item["id"],
                            "offset": comment_offset,
                            "count": 100,
                            "extended": 1,
                            "access_token": token,
                            "v": v}).json()
                        if "response" in comment_request and len(comment_request["response"]["items"]) > 0:
                            request_all_comments.extend(iter(comment_request["response"]["items"]))
                            logging.debug(comment_request["response"]["items"])
                            comment_offset += 100
                            time.sleep(time_wait)
                        else:
                            time.sleep(time_wait)
                            break
                    item["comments_user"] = []
                    item["comments_user"].append(request_all_comments)
                    logging.info(f"comments for {item['id']} are parsed")
                else:
                    logging.info(f"comments for {item['id']} are empty. passing this item...")
            requests_all.extend(iter(request["response"]["items"]))
            offset += 200
            time.sleep(time_wait)
        else:
            logging.info(f"wall_get parsing ended")
            time.sleep(time_wait)
            break
    return requests_all


def followers_get(id, token, v):
    data = {"user_id": id,
            "offset": 0,
            "count": 1000,
            "fields": "uid,first_name,last_name,deactivated,verified,sex,bdate,city,country,home_town,last_seen,status,"
                      "photo_max,photo_max_orig,online,lists,domain,has_mobile,counters,occupation,nickname,relatives,"
                      "contacts,site,education,universities,schools,status,relation,personal,connections,exports,"
                      "followers_count,can_see_all_posts,can_see_audio,can_write_private_message,timezone,screen_name,"
                      "wall_comments,activities,interests,music,movies,tv,books,games,about,quotes,can_post"}
    return make_request("users.getFollowers", data, 1000, token, v)


def groups_get(id, token, v):
    data = {"user_id": id,
            "extended": 1,
            "fields": "id,name,screen_name,is_closed,deactivated,is_admin,admin_level,is_member,invited_by,type,"
                      "has_photo,photo_50,photo_100,photo_200,activity,age_limits,can_create_topic,can_message,"
                      "can_post,can_see_all_posts,can_upload_doc,can_upload_video,city,contacts,counters,country,"
                      "cover,description,fixed_post,main_album_id,main_section,market,members_count,place,"
                      "public_date_label,site,status,trending,verified,wiki_page",
            "offset": 0,
            "count": 1000}
    return make_request("groups.get", data, 1000, token, v)


def messages_get(id, token, v):
    count = 0
    ids = ""
    requests_all = []
    while True:
        for k in range(count, 100 + count):
            ids += f"{str(k)},"
        request = requests.post(f"{api_url}messages.getById", data={
            "message_ids": ids,
            "extended": 1,
            "fields": "uid,first_name,last_name,deactivated,verified,sex,bdate,city,country,home_town,photo_max,"
                      "photo_max_orig,online,lists,domain,has_mobile,can_write_private_message,timezone,screen_name,"
                      "contacts,site,education,universities,schools,status,last_seen,followers_count,counters,occupation,"
                      "nickname,relatives,relation,personal,connections,exports,wall_comments,activities,interests,music,"
                      "movies,tv,books,games,about,quotes,can_post,can_see_all_posts,can_see_audio",
            "access_token": token,
            "v": v}).json()
        logging.debug(request)
        logging.debug(ids)
        logging.info(f"got messages.getById request for {ids}")
        if "response" in request and len(request["response"]["items"]) > 0:
            requests_all.append(request["response"])
            ids = ""
            count += 100
            time.sleep(time_wait)
        else:
            logging.info("nothing to parse")
            time.sleep(time_wait)
            break
    return requests_all


def wall_get(id, token, v):
    offset = 0
    requests_all = []
    while True:
        request = requests.post(f"{api_url}wall.get", data={
            "owner_id": id,
            "offset": offset,
            "count": 100,
            "filter": "all",
            "extended": 1,
            "access_token": token,
            "v": v}).json()
        logging.info(f"Received wall.get request. Offset: {offset}")
        logging.debug(request)
        if "response" in request and len(request["response"]["items"]) > 0:
            for item in request["response"]["items"]:
                if item["comments"]["count"] > 0:
                    comment_offset = 0
                    request_all_comments = []
                    while True:
                        comment_request = requests.post(f"{api_url}wall.getComments", data={
                            "owner_id": id,
                            "post_id": item["id"],
                            "offset": comment_offset,
                            "count": 100,
                            "preview_length": "0",
                            "extended": 1,
                            "access_token": token,
                            "v": v}).json()
                        if "response" in comment_request and len(comment_request["response"]["items"]) > 0:
                            request_all_comments.extend(iter(comment_request["response"]["items"]))
                            logging.debug(comment_request["response"]["items"])
                            comment_offset += 100
                            time.sleep(time_wait)
                        else:
                            time.sleep(time_wait)
                            break
                    item["comments_user"] = []
                    item["comments_user"].append(request_all_comments)
                    logging.info(f"comments for {item['id']} are parsed")
                else:
                    logging.info(f"comments for {item['id']} are empty. passing this item...")
            requests_all.extend(iter(request["response"]["items"]))
            offset += 100
            time.sleep(time_wait)
        else:
            logging.info(f"wall_get parsing ended")
            time.sleep(time_wait)
            break
    return requests_all


def market_get(id, token, v):
    data = {"owner_id": id,
            "count": 200,
            "offset": 0,
            "extended": 1,
            "need_variants": 1,
            "with_disabled": 1}
    return make_request("market.get", data, 200, token, v)


