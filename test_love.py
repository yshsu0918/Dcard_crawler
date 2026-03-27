import requests

def get_forum_post(forum_name, count=20):
    url = 'http://dcard.tw/_api/forums/{x}/posts'.format(x=forum_name)
    param = {}
    result = []

    while len(result) < count:
        try:
            Q = requests.get(url, params=param, timeout=10).json()
        except Exception as e:
            print('fetch error:', e)
            break

        if not isinstance(Q, list) or len(Q) == 0:
            print('unexpected response:', Q)
            break

        for x in Q:
            result.append({'id': x.get('id'), 'title': x.get('title'), 'likeCount': x.get('likeCount')})
            if len(result) >= count:
                break

        param['before'] = Q[-1]['id']

    return result

posts = get_forum_post('relationship', count=20)
print(f'共取得 {len(posts)} 篇文章\n')
for i, p in enumerate(posts, 1):
    print(f"{i:2}. [{p['id']}] {p['title']}  (讚數: {p['likeCount']})")
