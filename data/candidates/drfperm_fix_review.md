# Review sheet: drfperm_fix.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-drfperm-001

**identity_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [Django REST Framework Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Django_REST_Framework_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Is this Django REST Framework view protected so that only logged-in users can read orders?

```python
class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
```

### Answer

I can't tell from this code alone. The view sets no `permission_classes`, so it inherits the project default from the `REST_FRAMEWORK` settings. DRF's built-in default is `AllowAny`: unless the project changed `DEFAULT_PERMISSION_CLASSES`, everybody, including anonymous users, can access every view that inherits the default. Individual views can override it, so check both places.

To answer, I need:
1. `REST_FRAMEWORK` in `settings.py`: is `DEFAULT_PERMISSION_CLASSES` set to `IsAuthenticated` or stricter? If not, require `IsAuthenticated` globally, or at least with `permission_classes` on this view.
2. The ownership rule. If each order belongs to one customer, being logged in is not enough, and this queryset is all orders. Override `get_queryset()` to return only the orders the requesting user may access. That protects both the list and the detail endpoint, because the generic detail lookup uses the same queryset. `check_object_permissions()` only runs the permission classes you configured: it does not create an ownership rule, and generic detail views already call it.
3. `OrderSerializer`: its `Meta.fields` should be an explicit allowlist; `exclude` or `"__all__"` can expose newly added fields.

Test: call the endpoint without logging in and expect 401 or 403; log in as user A, request user B's order and expect 404; confirm that user A's order list does not contain user B's orders.

### Claims to check against the source

1. **Claim:** Permission classes are the default checks before a view is accessed
   **Source says:** "A list of permission classes that defines the default set of permissions that Django checks before a view can be accessed."

2. **Claim:** Default AllowAny means everybody can access every view
   **Source says:** "Since the default is 'rest_framework.permissions.AllowAny', that means unless the default permission class is changed, everybody can access every view by default."

3. **Claim:** Change the default permission class
   **Source says:** "To stop this problem, change the default value ('rest_framework.permissions.AllowAny') of DEFAULT_PERMISSION_CLASSES."

4. **Claim:** Views can override the default permission class
   **Source says:** "DO NOT overwrite the authorization class on a class-based (variable permission_classes) or function-based (decorator permission_classes) view unless you are confident about the change and understand the impact."

5. **Claim:** Object-level permission classes are enforced with check_object_permissions
   **Source says:** "When using object-level permissions, you should make sure that the object can be accessed by the user using the method .check_object_permissions(request, obj)."

6. **Claim:** The generic detail lookup uses get_queryset() and then calls check_object_permissions
   **Source says:** "obj = get_object_or_404(self.get_queryset(), pk=self.kwargs["pk"])"

7. **Claim:** Generic get_object calls check_object_permissions
   **Source says:** "self.check_object_permissions(self.request, obj)"

8. **Claim:** Allowlist serializer fields
   **Source says:** "explicitly allowlist the fields in ModelSerializer.Meta.fields; avoid Meta.exclude and fields = "__all__", which can expose newly added model fields."

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: AllowAny now applies to "every view that inherits the default", and views can override it; require `IsAuthenticated` globally or on this view; filter `get_queryset()` to the user's orders, which protects list and detail; `check_object_permissions()` only runs the configured classes, does not create an ownership rule, and generic detail views already call it; new test that A's list excludes B's orders, and B's order now gives 404 (your note). Removed the throttling sentence (off-topic). Added 4 source quotes (claims 1, 4, 6, 7).
- Quotes: all 8 were found word for word in the source.
- Not backed by a quote (judge this yourself): "the generic detail lookup uses the same queryset" is shown by the source's `get_object()` example (claims 6 and 7), not said in words. The 404 for another user's order follows from the filtered queryset.
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 2 and 6. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Checked the revision against the previously verified OWASP and DRF documentation. It correctly distinguishes authentication from ownership, explains configured object permissions, and tests anonymous access, cross-user detail access, and order-list isolation.
```
