// Класс Product для представления информации о продукте
class Product {
    id: number;
    name: string;
    price: number;

    constructor(id: number, name: string, price: number) {
        this.id = id;
        this.name = name;
        this.price = price;
    }

    // Метод для получения информации о продукте
    getInfo(): string {
        return `ID: ${this.id}, Название: ${this.name}, Цена: ${this.price} руб.`;
    }
}

export default Product;