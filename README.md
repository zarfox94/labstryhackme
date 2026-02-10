## Bulk Deletion of Birthday Entries via Insecure API

This script demonstrates how an insecure API can be abused due to **broken access control** and **unsafe HTTP methods**.

The target application is part of the TryHackMe lab:

🔗 **TryHackMe – DOM Based Attacks**  
https://tryhackme.com/room/dombasedattacks

---

### What the Script Does

The script performs the following actions automatically:

1. Fetches all birthday entries from the API  
2. Extracts every entry ID  
3. Sends a DELETE request for each ID  
4. Removes all records without authentication  

This behavior is possible because the backend does not enforce proper authorization checks.

---

### Code Breakdown

```python
import requests
