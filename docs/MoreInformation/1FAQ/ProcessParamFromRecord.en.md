# A process parameter does not take the value I pass

If running a process shows this error:

```
Parameter RequestId takes its value from the record ({{RequestId}}) and the process was run without a record
```

or the process runs with a value other than the one you passed, the parameter is **hidden** or **locked** and the server decides its value.

For security, Flexygo **ignores the value sent by the browser** for those parameters, whether it comes from the form, from the page defaults or from code such as `flexygo.nav.execProcess` or `flexygo.Process.run`. The user cannot change that value in the form, so it is not accepted any other way either.

## When the server decides

A hidden or locked parameter takes the server's value if its default value is one of these:

| Default value | Value the process receives |
|---|---|
| A field of the record, for example `{{RequestId}}` | The one of the record the process runs on. Any column of the object's table counts, not only the configured properties |
| The user or their context: `{{currentReference}}`, `{{currentRole}}`, `{{currentUserCultureId}}`, a context variable… | The signed-in user's |
| A date: `{{currentDate}}`, `{{currentDateTime}}`… | The server's |
| A fixed value, for example `2`, in a **locked** parameter | That fixed value |

In any other case, the value sent is used:

- the parameter is visible and not locked;
- it has no default value;
- the default value has a `{{…}}` that only the page can give, because it is not a field of the record, of the user, or a date;
- it is a fixed value in a hidden parameter that is not locked.

If the process opens with its **form**, nothing changes: the form shows and sends the server's value. What changes is running it **directly** with values: processes whose parameters are all hidden and receive the page defaults, `execProcess` with parameters, `flexygo.Process.run`, chained processes, or `JSforParams` and `LoadProcessName` that change the value of a hidden parameter.

## Cases and how to adapt them

### 1. It runs with an object but no record

The error above appears: the default value is a field of the record and there is no record to take it from. For example, a button with `objectname="MyObject"` and `objectwhere=""`.

- **Pass it the record's `objectWhere`**. The parameter takes the record's value and does not need to be sent:

    ```javascript
    // Before: without a record, the value sent is ignored
    flexygo.nav.execProcess('MyProcess', 'MyObject', '', null, [{ key: 'RequestId', value: '929' }], 'current');

    // After: with the record it runs on
    flexygo.nav.execProcess('MyProcess', 'MyObject', objectWhere, null, null, 'current');
    ```

- Or **do not pass the object**, if the process does not work on a record: without an object, `{{Field}}` is filled with the value sent.

### 2. It runs on the record, but sends another value for the field

The value you send is not used. **From 10.1** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> the process is not run and a message says so; in 10.0 it runs with the record's **current** value, with no warning. This happens with a status change, for example: the `StatusId` parameter is locked with default value `{{StatusId}}`, and the code sends the new status.

- If the parameter carries a **new value**, its default value cannot be the record's field. Leave it **without a default value**, or use a name that only the page gives (`{{NewStatusId}}`) and pass it under that name in the defaults.
- If you need both, the current value and the new one, use **two parameters**: one with `{{StatusId}}` and another for the new one.

### 3. It acts on behalf of another user or employee

The user you send is not used. **From 10.1** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> the process is not run and a message says so; in 10.0 it runs with the **signed-in** user, with no warning. This happens when the parameter's default value is `{{currentReference}}` and the code sends another, for example:

- a clock-in terminal where each employee types their code;
- a manager doing something on another employee's record.

How to adapt it:

- Remove `{{currentReference}}` from the default value, or use a name that only the page gives (`{{EmployeeId}}`). The value sent is then accepted.
- **Check inside the process** that the signed-in user may act on that employee, for example by their role. That check belongs to the process.

### 4. A locked fixed value the caller wants to change

In a **locked** parameter with a fixed value, for example `2`, any other value you send is not used. **From 10.1** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> the process is not run and a message says so; in 10.0 it runs with the **fixed** value, with no warning.

- If the caller must be able to change it, **unlock it**. A fixed value in a hidden, unlocked parameter accepts the value sent.
- If it must show in the form without being editable and still come from outside, use a name that only the page gives (`{{InitialStatus}}`) instead of the fixed value.

### 5. `JSforParams` or `LoadProcessName` change a hidden or locked parameter

If they change the value of a parameter whose value the server decides, the changed value is not used. **From 10.1** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> the process is not run and a message says so; in 10.0 it runs with the **server's** value, with no warning.

- The same rule applies: the parameter the script calculates must not have a record field or user data as its default value. Leave it without a default value or with a name that only the page gives.
- Or do that calculation **inside the process**, where the value cannot be tampered with.

### 6. The record field is empty and the page sends a value

If the record's field is empty, the default value the page sends with the same name is not used. **From 10.1** <span class="fh-version-tag" title="Available since version 10.1">10.1+</span> the process is not run and a message says so; in 10.0 it runs with the parameter **empty**, with no warning.

- Use a name for the page value that is not a record field (`{{RequestIdFromPage}}`), or calculate the value inside the process.

### 7. Chained processes

The second process in a chain (`AfterExec`) runs on the same record. Its hidden parameters with `{{Field}}` take the record's value, not what the first process calculated.

- If the second one needs a calculated value, its default value must not be the record's field (cases 2 and 5).

## If a parameter must be forced for some users and free for others

The parameter's configuration cannot express "forced except for this role". There are two ways to solve it:

- **Inside the process**: receive the value and check who sends it.
- **With two processes**: one with the forced value and one without it, each with its own security.

!!! note
    Removing `{{Field}}` from the default value makes the value sent accepted, but then the process form no longer fills it from the record. If the form needs it, use a name that only the page gives or a second parameter.

!!! warning
    Removing the default value does not protect what the user chooses: the process accepts whatever value it is sent. Check it in the stored procedure, or use one process per button with the value locked and fixed and its own permission.
