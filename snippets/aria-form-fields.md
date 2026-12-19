# Accessible form errors

Notes from reading up on form accessibility:

- Set `aria-invalid="true"` on the field only while it has an error.
- Give the error text an `id` and point to it with `aria-describedby`.
- Keep the hint and the error as separate ids so both can be referenced.
- Do not rely on colour alone to show an error. Add text.

```html
<label for="email">Email</label>
<input id="email" type="email" aria-invalid="true" aria-describedby="email-error">
<p id="email-error">Enter a valid email address.</p>
```
