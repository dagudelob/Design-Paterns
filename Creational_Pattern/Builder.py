"""
Intent: 
Builder is a creational design pattern that lets you construct complex objects step by step. The pattern allows you to produce different types and representations of an object using the same construction code.

Problem:
Imagine a complex object that requires laborious, step-by-step initialization of many fields and nested objects. Such initialization code is usually buried inside a monstrous constructor with lots of parameters. Or even worse: scattered all over the client code.

For example, let’s think about how to create a House object. To build a simple house, you need to construct four walls and a floor, install a door, fit a pair of windows, and build a roof. But what if you want a bigger, brighter house, with a backyard and other goodies (like a heating system, plumbing, and electrical wiring)?

The simplest solution is to extend the base House class and create a set of subclasses to cover all combinations of the parameters. But eventually you’ll end up with a considerable number of subclasses. Any new parameter, such as the porch style, will require growing this hierarchy even more.

There’s another approach that doesn’t involve breeding subclasses. You can create a giant constructor right in the base House class with all possible parameters that control the house object. While this approach indeed eliminates the need for subclasses, it creates another problem.

In most cases most of the parameters will be unused, making the constructor calls pretty ugly. For instance, only a fraction of houses have swimming pools, so the parameters related to swimming pools will be useless nine times out of ten.

Solution
The Builder pattern suggests that you extract the object construction code out of its own class and move it to separate objects called builders.

The pattern organizes object construction into a set of steps (buildWalls, buildDoor, etc.). To create an object, you execute a series of these steps on a builder object. The important part is that you don’t need to call all of the steps. You can call only those steps that are necessary for producing a particular configuration of an object.

Some of the construction steps might require different implementation when you need to build various representations of the product. For example, walls of a cabin may be built of wood, but the castle walls must be built with stone.

In this case, you can create several different builder classes that implement the same set of building steps, but in a different manner. Then you can use these builders in the construction process (i.e., an ordered set of calls to the building steps) to produce different kinds of objects.

For example, imagine a builder that builds everything from wood and glass, a second one that builds everything with stone and iron and a third one that uses gold and diamonds. By calling the same set of steps, you get a regular house from the first builder, a small castle from the second and a palace from the third. However, this would only work if the client code that calls the building steps is able to interact with builders using a common interface.

Director
You can go further and extract a series of calls to the builder steps you use to construct a product into a separate class called director. The director class defines the order in which to execute the building steps, while the builder provides the implementation for those steps.

Having a director class in your program isn’t strictly necessary. You can always call the building steps in a specific order directly from the client code. However, the director class might be a good place to put various construction routines so you can reuse them across your program.

In addition, the director class completely hides the details of product construction from the client code. The client only needs to associate a builder with a director, launch the construction with the director, and get the result from the builder.

Structure

Pseudocode
This example of the Builder pattern illustrates how you can reuse the same object construction code when building different types of products, such as cars, and create the corresponding manuals for them.


A car is a complex object that can be constructed in a hundred different ways. Instead of bloating the Car class with a huge constructor, we extracted the car assembly code into a separate car builder class. This class has a set of methods for configuring various parts of a car.

If the client code needs to assemble a special, fine-tuned model of a car, it can work with the builder directly. On the other hand, the client can delegate the assembly to the director class, which knows how to use a builder to construct several of the most popular models of cars.

You might be shocked, but every car needs a manual (seriously, who reads them?). The manual describes every feature of the car, so the details in the manuals vary across the different models. That’s why it makes sense to reuse an existing construction process for both real cars and their respective manuals. Of course, building a manual isn’t the same as building a car, and that’s why we must provide another builder class that specializes in composing manuals. This class implements the same building methods as its car-building sibling, but instead of crafting car parts, it describes them. By passing these builders to the same director object, we can construct either a car or a manual.

The final part is fetching the resulting object. A metal car and a paper manual, although related, are still very different things. We can’t place a method for fetching results in the director without coupling the director to concrete product classes. Hence, we obtain the result of the construction from the builder which performed the job.

Applicability
Use the Builder pattern to get rid of a “telescoping constructor”.
Say you have a constructor with ten optional parameters. Calling such a beast is very inconvenient; therefore, you overload the constructor and create several shorter versions with fewer parameters. These constructors still refer to the main one, passing some default values into any omitted parameters.

The Builder pattern lets you build objects step by step, using only those steps that you really need. After implementing the pattern, you don’t have to cram dozens of parameters into your constructors anymore.

Use the Builder pattern when you want your code to be able to create different representations of some product (for example, stone and wooden houses).

 The Builder pattern can be applied when construction of various representations of the product involves similar steps that differ only in the details.

The base builder interface defines all possible construction steps, and concrete builders implement these steps to construct particular representations of the product. Meanwhile, the director class guides the order of construction.

 Use the Builder to construct Composite trees or other complex objects.

 The Builder pattern lets you construct products step-by-step. You could defer execution of some steps without breaking the final product. You can even call steps recursively, which comes in handy when you need to build an object tree.

A builder doesn’t expose the unfinished product while running construction steps. This prevents the client code from fetching an incomplete result.

 How to Implement
Make sure that you can clearly define the common construction steps for building all available product representations. Otherwise, you won’t be able to proceed with implementing the pattern.

Declare these steps in the base builder interface.

Create a concrete builder class for each of the product representations and implement their construction steps.

Don’t forget about implementing a method for fetching the result of the construction. The reason why this method can’t be declared inside the builder interface is that various builders may construct products that don’t have a common interface. Therefore, you don’t know what would be the return type for such a method. However, if you’re dealing with products from a single hierarchy, the fetching method can be safely added to the base interface.

Think about creating a director class. It may encapsulate various ways to construct a product using the same builder object.

The client code creates both the builder and the director objects. Before construction starts, the client must pass a builder object to the director. Usually, the client does this only once, via parameters of the director’s class constructor. The director uses the builder object in all further construction. There’s an alternative approach, where the builder is passed to a specific product construction method of the director.

The construction result can be obtained directly from the director only if all products follow the same interface. Otherwise, the client should fetch the result from the builder.

 Pros and Cons
 You can construct objects step-by-step, defer construction steps or run steps recursively.
 You can reuse the same construction code when building various representations of products.
 Single Responsibility Principle. You can isolate complex construction code from the business logic of the product.
 The overall complexity of the code increases since the pattern requires creating multiple new classes.
 Relations with Other Patterns
Many designs start by using Factory Method (less complicated and more customizable via subclasses) and evolve toward Abstract Factory, Prototype, or Builder (more flexible, but more complicated).

Builder focuses on constructing complex objects step by step. Abstract Factory specializes in creating families of related objects. Abstract Factory returns the product immediately, whereas Builder lets you run some additional construction steps before fetching the product.

You can use Builder when creating complex Composite trees because you can program its construction steps to work recursively.

You can combine Builder with Bridge: the director class plays the role of the abstraction, while different builders act as implementations.

Abstract Factories, Builders and Prototypes can all be implemented as Singletons.

"""


# The Builder pattern makes sense only when your products are quite complex and
# require extensive configuration. The following two products are related, although
# they don't have a common interface.
class Car:
    """A car can have a GPS, trip computer and some number of
    seats. Different models of cars (sports car, SUV,
    cabriolet) might have different features installed or
    enabled."""
    def __init__(self):
        self.seats = None
        self.engine = None
        self.trip_computer = False
        self.gps = False

    def __str__(self):
        info = [
            f"Seats: {self.seats}",
            f"Engine: {self.engine.__class__.__name__}",
            f"Trip Computer: {'Yes' if self.trip_computer else 'No'}",
            f"GPS: {'Yes' if self.gps else 'No'}"
        ]
        return "Car Configuration:\n" + "\n".join(info)

class Manual:
    """Each car should have a user manual that corresponds to
    the car's configuration and describes all its features."""
    def __init__(self):
        self.content = []

    def add_content(self, section):
        self.content.append(section)

    def __str__(self):
        return "Car Manual:\n" + "\n".join(self.content)

# The builder interface specifies methods for creating the different parts
# of the product objects. In Python, an abstract base class is used.
from abc import ABC, abstractmethod

class Builder(ABC):
    """The builder interface."""
    @abstractmethod
    def reset(self):
        pass

    @abstractmethod
    def set_seats(self, number):
        pass

    @abstractmethod
    def set_engine(self, engine):
        pass

    @abstractmethod
    def set_trip_computer(self, has_trip_computer):
        pass

    @abstractmethod
    def set_gps(self, has_gps):
        pass

# The concrete builder classes follow the builder interface and
# provide specific implementations of the building steps.
class CarBuilder(Builder):
    """Concrete builder for creating a car object."""
    def __init__(self):
        self.product = None
        self.reset()

    def reset(self):
        self.product = Car()

    def set_seats(self, number):
        self.product.seats = number

    def set_engine(self, engine):
        self.product.engine = engine

    def set_trip_computer(self, has_trip_computer):
        self.product.trip_computer = has_trip_computer

    def set_gps(self, has_gps):
        self.product.gps = has_gps

    def get_product(self):
        """Returns the built car and resets the builder."""
        product = self.product
        self.reset()
        return product

class CarManualBuilder(Builder):
    """Concrete builder for creating a car manual."""
    def __init__(self):
        self.product = None
        self.reset()

    def reset(self):
        self.product = Manual()

    def set_seats(self, number):
        self.product.add_content(f" - Documenting car seat features for {number} seats.")

    def set_engine(self, engine):
        self.product.add_content(f" - Adding engine instructions for {engine.__class__.__name__}.")

    def set_trip_computer(self, has_trip_computer):
        if has_trip_computer:
            self.product.add_content(" - Adding trip computer instructions.")

    def set_gps(self, has_gps):
        if has_gps:
            self.product.add_content(" - Adding GPS instructions.")

    def get_product(self):
        """Returns the built manual and resets the builder."""
        product = self.product
        self.reset()
        return product

# The director is only responsible for executing the building steps
# in a particular sequence.
class Director:
    """The director works with any builder instance that the
    client code passes to it."""
    def construct_sports_car(self, builder: Builder):
        builder.set_seats(2)
        builder.set_engine(SportsEngine())
        builder.set_trip_computer(True)
        builder.set_gps(True)

    def construct_suv(self, builder: Builder):
        builder.set_seats(4)
        builder.set_engine(SUVEngine())
        builder.set_trip_computer(True)
        builder.set_gps(False)

# Dummy engine classes for demonstration
class SportsEngine:
    pass

class SUVEngine:
    pass

# The client code creates a builder object, passes it to the
# director and then initiates the construction process.
def main():
    director = Director()

    # Build a car
    car_builder = CarBuilder()
    director.construct_sports_car(car_builder)
    car = car_builder.get_product()
    print(car)
    print("-" * 20)

    # Build a car manual for the same configuration
    manual_builder = CarManualBuilder()
    director.construct_sports_car(manual_builder)
    manual = manual_builder.get_product()
    print(manual)
    print("-" * 20)

    # Build another type of car, an SUV
    suv_builder = CarBuilder()
    director.construct_suv(suv_builder)
    suv = suv_builder.get_product()
    print(suv)
    print("-" * 20)

    # Build a manual for the SUV
    suv_manual_builder = CarManualBuilder()
    director.construct_suv(suv_manual_builder)
    suv_manual = suv_manual_builder.get_product()
    print(suv_manual)

if __name__ == "__main__":
    main()