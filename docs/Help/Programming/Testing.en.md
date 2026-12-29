# Test Automation { .fh-title-with-image }

![flexygo](../../docs_assets/images/FlexygoLogo.png){ .fh-image-of-title }

Test Automation are an important value when evaluating and verifying the correct functioning of our applications. In fact tests are just small programs used to verify that the results of our application are correct or that no type of mal function is occurring. The test is not more than a piece of code that is compiled in a dll and can be executed either from the programmers IDE, an Integration Machine or by **flexygo** itself. 

**flexygo** allows us not only to have **flexygo**'s own tests, but also the possibility of including any test dll that we need for our products or solutions. It's as easy as to inform in the test section of the location of the new testing dll. From this moment onwards as soon as we execute a diagnosis of our solution, it will pass as many unit or integration test that are available in the different dll.

You can find more information about testing with **flexygo** here [Test Unitario](https://docs.flexygo.com/develop/readme.html#TestUnitario)
{: .flx-warning-card }

![Dll Test management](../../docs_assets/images/Custom_DLL/testing2.PNG "Image 1. Dll Test management")

## Test Example

The tests of Flexygo 10 use **xUnit**. The tests screen lists the `[Fact]` methods of the classes marked with `[Collection(...)]`: those are the ones that check the installation and need its database. Plain unit tests, without a collection, do not appear on the screen; the integration machine runs them with `dotnet test`.

The collection is what prepares Flexygo before the tests: it reads the configuration (`conf/appsettings.json` and `conf/appsettings.local.json`), opens the connection and signs in a user. A product can use the same preparation as Flexygo's tests by declaring, in its own dll, a collection with their fixture, `flexygo_UnitTest.TestConfToken`:

```csharp
using Xunit;

[CollectionDefinition("Product Test Collection")]
public class ProductTestCollection : ICollectionFixture<flexygo_UnitTest.TestConfToken> { }
```

In the example, a test checks that no order has been left without a customer:

```csharp
using System;
using FLEXYGO.Data;
using Xunit;

[Collection("Product Test Collection")]
public class OrdersTests
{
    /// <summary>
    /// Every order has a customer.
    /// </summary>
    [Fact]
    public void EveryOrderHasACustomer()
    {
        var dm = new DataManager("DataConnectionString");
        try
        {
            int orphans = Convert.ToInt32(dm.GetValue("SELECT COUNT(*) AS n FROM Orders WHERE CustomerId IS NULL", "n"));
            Assert.Equal(0, orphans);
        }
        finally
        {
            dm.Close();
        }
    }
}
```

## Exclude tests

A test can make sense in one place and not in another. For example, `TestMissingTranslations` and `TestMissingExportedIcons`, from Flexygo's tests, check the configuration of Flexygo itself, not that of a product. There are two ways to leave them out, depending on where the tests run, and a test should be marked for both.

### On the tests screen

The screen skips the tests that carry the `TestCategory` attribute with the value of the **Exclude Categories** field of their dll. In Flexygo's dll that value is `ExcludeClient`.

![Exclude dll Tests ](../../docs_assets/images/Custom_DLL/testing1.PNG "Image 2. Exclude dll Tests")

xUnit has no such attribute: the dll declares a class of its own with that name, and the screen recognizes it by its name and by the text it receives.

```csharp
using System;

[AttributeUsage(AttributeTargets.Method)]
internal class TestCategoryAttribute : Attribute
{
    public TestCategoryAttribute(string category)
    {
        Category = category;
    }

    public string Category { get; }
}
```

### With dotnet test

`dotnet test` does not know that attribute, so it cannot filter by it on the integration machine. For that, the test also carries an xUnit `Trait` with the same category:

```csharp
[Fact]
[TestCategory("ExcludeClient")]
[Trait("Category", "ExcludeClient")]
public void TestMissingTranslations()
{
    // Checks that every text of Flexygo is translated in the active cultures
}
```

And the step that runs Flexygo's tests in a product leaves them out with `--filter`:

```powershell
dotnet test .\<Product>.Backend\Flexygo.UnitTest.dll --filter "Category!=ExcludeClient"
```

The versions of Flexygo before this change only mark those two tests with `TestCategory`, and the category filter does not leave them out. With them, leave them out by name:

```powershell
dotnet test .\<Product>.Backend\Flexygo.UnitTest.dll --filter "FullyQualifiedName!~TestMissingTranslations&FullyQualifiedName!~TestMissingExportedIcons"
```
