<?php
// process.php
// Este arquivo PHP é responsável por processar os dados enviados pelo formulário HTML via método POST.

// Verifica se o método de requisição utilizado é POST
if ($_SERVER["REQUEST_METHOD"] == "POST") {

    // Recupera o valor do campo 'name' enviado pelo formulário e aplica a função htmlspecialchars
    // Para evitar a execução de código HTML ou JavaScript (proteção contra XSS)
    $name = htmlspecialchars(trim($_POST['name']));

    // Recupera o valor do campo 'email' enviado pelo formulário e aplica a função htmlspecialchars
    // Para sanitizar o dado e evitar injeção de código malicioso
    $email = htmlspecialchars(trim($_POST['email']));

    // Recupera o valor do campo 'message' enviado pelo formulário e aplica a função htmlspecialchars
    // Para garantir que o conteúdo seja exibido como texto puro
    $message = htmlspecialchars(trim($_POST['message']));

    // Aqui você pode adicionar código para salvar os dados em um banco de dados, enviar um email, etc.
    // Por enquanto, vamos apenas exibir os dados recebidos.

    // Exibe um título indicando que os dados foram recebidos
    echo "<h2>Dados Recebidos</h2>";

    // Exibe o nome recebido, com formatação HTML para destaque
    echo "<p><strong>Nome:</strong> $name</p>";

    // Exibe o email recebido, com formatação HTML para destaque
    echo "<p><strong>Email:</strong> $email</p>";

    // Exibe a mensagem recebida, com formatação HTML para destaque
    echo "<p><strong>Mensagem:</strong> $message</p>";
} else {
    // Caso o método de requisição não seja POST, exibe uma mensagem de erro
    echo "Método de requisição inválido.";
}