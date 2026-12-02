# Automatización de tests { .fh-title-with-image }

![flexygo](../../docs_assets/images/FlexygoLogo.png){ .fh-image-of-title }

La Automatización de Pruebas es un valor importante al evaluar y verificar el correcto funcionamiento de nuestras aplicaciones. De hecho, las pruebas son solo pequeños programas usados para verificar que los resultados de nuestra aplicación son correctos o que no ocurre ningún tipo de mal funcionamiento. La prueba no es más que un pedazo de código que se compila en una dll y puede ser ejecutado ya sea desde el IDE del programador, una Máquina de Integración o por flexygo mismo.

Flexygo nos permite no solo tener las propias pruebas de flexygo, sino también la posibilidad de incluir cualquier dll de prueba que necesitemos para nuestros productos o soluciones. Es tan fácil como informar en la sección de pruebas la ubicación de la nueva dll de pruebas. A partir de este momento, tan pronto como ejecutemos un diagnóstico de nuestra solución, pasará tantas pruebas unitarias o de integración que estén disponibles en las diferentes dll. 

Puedes encontrar más información sobre pruebas con flexygo aquí [Test Unitario](https://docs.flexygo.com/develop/readme.html#TestUnitario).
{: .flx-warning-card }

![Dll Test management](../../docs_assets/images/Custom_DLL/testing2.PNG "Imagen 1. Gestión de Pruebas Dll")

## Ejemplo de test

Los tests de Flexygo 10 son de **xUnit**. La pantalla de tests lista los métodos `[Fact]` de las clases que llevan `[Collection(...)]`: son los que comprueban la instalación y necesitan su base de datos. Los tests unitarios puros, sin colección, no salen en la pantalla; los ejecuta la máquina de integración con `dotnet test`.

La colección es la que prepara Flexygo antes de los tests: lee la configuración (`conf/appsettings.json` y `conf/appsettings.local.json`), abre la conexión y entra con un usuario. Un producto puede usar la misma preparación que los tests de Flexygo declarando en su dll una colección con su fixture, `flexygo_UnitTest.TestConfToken`:

```csharp
using Xunit;

[CollectionDefinition("Product Test Collection")]
public class ProductTestCollection : ICollectionFixture<flexygo_UnitTest.TestConfToken> { }
```

En el ejemplo, un test comprueba que ningún pedido se ha quedado sin cliente:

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

## Excluir tests

Un test puede tener sentido en un sitio y no en otro. Por ejemplo, `TestMissingTranslations` y `TestMissingExportedIcons`, de los tests de Flexygo, revisan la configuración del propio Flexygo, no la de un producto. Hay dos formas de dejarlos fuera, según dónde se ejecuten los tests, y conviene marcar el test para las dos.

### En la pantalla de tests

La pantalla salta los tests que llevan el atributo `TestCategory` con el valor del campo **Excluir categorías** de su dll. En la dll de Flexygo ese valor es `ExcludeClient`.

![Exclude dll Tests ](../../docs_assets/images/Custom_DLL/testing1.PNG "Imagen 2. Excluir tests de la dll")

xUnit no trae ese atributo: la dll declara una clase propia con ese nombre, y la pantalla la reconoce por el nombre y por el texto que recibe.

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

### Con dotnet test

`dotnet test` no conoce ese atributo, así que no sirve para filtrar en la máquina de integración. Para eso el test lleva además un `Trait` de xUnit con la misma categoría:

```csharp
[Fact]
[TestCategory("ExcludeClient")]
[Trait("Category", "ExcludeClient")]
public void TestMissingTranslations()
{
    // Checks that every text of Flexygo is translated in the active cultures
}
```

Y el paso que ejecuta los tests de Flexygo en un producto los deja fuera con `--filter`:

```powershell
dotnet test .\<Producto>.Backend\Flexygo.UnitTest.dll --filter "Category!=ExcludeClient"
```

Las versiones de Flexygo anteriores a este cambio solo marcan esos dos tests con `TestCategory`, y el filtro por categoría no los excluye. Con ellas hay que dejarlos fuera por su nombre:

```powershell
dotnet test .\<Producto>.Backend\Flexygo.UnitTest.dll --filter "FullyQualifiedName!~TestMissingTranslations&FullyQualifiedName!~TestMissingExportedIcons"
```
