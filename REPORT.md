# Django Signals Report

## 1. Slug Generation (pre_save)
**Signal:** `pre_save`  
**Model:** `Post`  
**Purpose:** Auto-generate slug from title if missing.  
**Arguments used:** `sender`, `instance`  
**Sample Output:**  
`Slug auto-generated for Post: my-first-post`

---

## 2. Welcome Notification (post_save)
**Signal:** `post_save`  
**Model:** `User`  
**Purpose:** Send a welcome email when a user is created.  
**Arguments used:** `sender`, `instance`, `created`  
**Sample Output:**  
`Sending welcome email to test@example.com...`

---

## 3. Pre-Deletion Backup (pre_delete)
**Signal:** `pre_delete`  
**Model:** `Post`  
**Purpose:** Copy Post data to DeletedPost before deletion.  
**Arguments used:** `sender`, `instance`  
**Sample Output:**  
`Backup created for deleted post: My First Post`

---

## 4. Many-to-Many Change Tracking (m2m_changed)
**Signal:** `m2m_changed`  
**Model:** `Post.tags`  
**Purpose:** Track additions/removals of tags.  
**Arguments used:** `sender`, `instance`, `action`, `pk_set`  
**Sample Output:**  
`[2025-09-16 10:00:00] Adding tags {1, 2} to Post 'My First Post'`  
`[2025-09-16 10:01:00] Removed tags {1} from Post 'My First Post'`

---

## 5. SQL Query Logging
Enabled in `signals_demo` command using `connection.queries`.

---
