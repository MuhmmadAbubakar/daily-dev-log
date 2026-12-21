# Accessible form checklist

Small checks I use before calling a form done:

- Every input has a visible label tied to it with for and id.
- Error text is linked with aria-describedby, not only shown in red.
- Invalid fields set aria-invalid so screen readers announce the state.
- Focus moves to the first error after a failed submit.
- Placeholder text is a hint, never a replacement for a label.
- The whole form works with keyboard only, in a sensible tab order.
