# A process parameter does not take the value I pass

If running a process shows this error:

```
Parameter RequestId takes its value from the record ({{RequestId}}) and the process was run without a record
```

or the process runs with a value other than the one you passed, the parameter meets these two conditions:

- it is marked as **hidden** or **locked**;
- its default value comes from the record, for example `{{RequestId}}`.

For security, Flexygo gives those parameters the value of the record the process runs on and **ignores the one sent by the browser**, whether from the form or from code such as `flexygo.nav.execProcess`. The user cannot change that value in the form, so it is not accepted any other way either.

If the process runs **without a record**, there is nowhere to take the value from, and Flexygo says so with the error above instead of sending the parameter empty.

## Solution

Choose the one that fits how the process is used:

1. **Run it on the record.** Pass the record's `objectWhere` instead of an empty string. The parameter takes the record's value and does not need to be sent:

    ```javascript
    // Before: without a record, the value sent is ignored
    flexygo.nav.execProcess('MyProcess', 'MyObject', '', null, [{ key: 'RequestId', value: '929' }], 'current');

    // After: with the record it runs on
    flexygo.nav.execProcess('MyProcess', 'MyObject', objectWhere, null, null, 'current');
    ```

    `objectWhere` is the record's, the same one the screen showing it uses.

2. **Leave the parameter visible and not locked**, if it really has to receive a value from outside. Then the value sent is used.

3. **Split the two uses into two processes**: one bound to the record, with the `{{Field}}` default value, and another to run directly, without that default value.

!!! note
    Removing `{{Field}}` from the default value also makes the value sent be accepted, but then the process form no longer fills it in from the record.
