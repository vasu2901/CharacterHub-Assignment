## Task:

### Implement an API endpoint for the scenario below:

- Imagine that a frontend design has been drafted to present data that we already have in our DB: `Posts` and `Comments`. 

  * The design is an infinite scrolling list of `Posts`.

- The list of `Posts` should be ordered by timestamp, latest first. 

- Some `Posts` will have `Comments`. 

- For each `Post` in this list, we want to show up to 3 `Comments` for that `Post` (`Comments` also sorted latest first).

  * For each `Post`: we will need to display a `Post`'s text, timestamp, `Comment` count, and author's username.

  * For `Comments`: we will need to display a `Comment`'s text, timestamp, and author's username.

- Include basic documentation on how to use your new endpoint.

### Follow-up Q: 
- Instead of sorting comments by timestamp, how would you fetch 3 random comments associated to a given post?

#### Ans
Instead of sorting comments, I would have simply fetched 3 random comments by passing `?`
in `order_by` function. This would result in random ordering of queryset.  

---

## To get started:

1. Set up a virtualenv for this project (The author used Python 3.10.14)

- Example: `pyenv local myvirtualenv` (or however you set up Python virtualenvs)

2. Install dependencies: `pip install -r requirements.txt`

3. Migrate database `python manage.py migrate`

4. Now head to apps/demo/views.py and complete the assignment!

- Run tests via `python manage.py test apps` or
- check server after running via `python manage.py runserver`


---

# 📌 Posts API Usage

## 🔹 Endpoint

### Get Posts (with top 3 comments)

```
GET /api/posts/
```

#### Query Parameters

* `page` → Page number.
* `page_size` → Number of posts per page.
  Defaults to `10`. Maximum is `50`.

#### Example Request

```
GET /api/posts/?page=1&page_size=10
```

#### Example Response

```json
{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": "af590808-b3e3-4c57-997d-cf0793931e57",
            "text": "This is first post.",
            "timestamp": "2025-09-01T16:33:37.102456Z",
            "author": "tempadmin",
            "comment_count": 1,
            "comments": [
                {
                    "id": "8fb6c365-3663-46b7-9f6f-afe0b6b16325",
                    "text": "This is first comment on first post",
                    "timestamp": "2025-09-01T16:33:53.405945Z",
                    "author": "tempadmin"
                }
            ]
        }
    ]
}
```


## ⚙️ Features

* Posts are sorted using timestamp value in reversed order i.e, recent posts will come first.
* Each post includes:

  * `id`, `text`, `timestamp`
  * `author` (username)
  * `comment_count`
  * Up to **3 most recent comments**.
* Each post comment includes:

  * `id`, `text`, `timestamp`
  * `author` (username).

---
