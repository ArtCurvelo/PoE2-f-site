// Pedido de build feito pelo formulario do site (nao precisa de conta)
query build_request verb=POST {
  api_group = "Authentication"

  input {
    text link filters=trim
    text game? filters=trim
    text class? filters=trim
    text difficulty? filters=trim
    text contact? filters=trim
  }

  stack {
    precondition ($input.link != "") {
      error_type = "inputerror"
      error = "Link obrigatorio."
    }
  
    db.add build_request {
      data = {
        created_at: "now"
        link      : $input.link
        game      : $input.game
        class     : $input.class
        difficulty: $input.difficulty
        contact   : $input.contact
        status    : "novo"
      }
    } as $r
  }

  response = {id: $r.id}
}
