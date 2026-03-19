#include <stdio.h>

int main() {
    float valor, total;
    char opcao;

    printf("Digite o valor da compra: ");
    scanf("%f", &valor);

    printf("Escolha a forma de pagamento:\n");
    printf("A - A vista (dinheiro/PIX) - 15%% de desconto\n");
    printf("B - Debito - 5%% de desconto\n");
    printf("C - 2x sem juros\n");
    printf("D - Mais de 2x - 10%% de juros\n");
    printf("Opcao: ");
    scanf(" %c", &opcao);

    if (opcao == 'A' || opcao == 'a') {
        total = valor * 0.85;
    }
    else if (opcao == 'B' || opcao == 'b') {
        total = valor * 0.95;
    }
    else if (opcao == 'C' || opcao == 'c') {
        total = valor;
        printf("Valor em 2x de: %.2f\n", valor / 2);
    }
    else if (opcao == 'D' || opcao == 'd') {
        total = valor * 1.10;
    }
    else {
        printf("Opcao invalida!\n");
        return 1;
    }

    printf("Valor final a pagar: %.2f\n", total);

    return 0;
}
