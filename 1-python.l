%{
#include<stdio.h>
%}

%%

def|if|else|elif|for|while|return|import|from|class|print { printf("Keyword : %s\n", yytext); }

[0-9]+ { printf("Number : %s\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]* { printf("Identifier : %s\n", yytext); }

[\+\-\*/=<>] { printf("Operator : %s\n", yytext); }

[\(\)\{\}\[\]\:\,\.\;] { printf("Special Symbol : %s\n", yytext); }

\"[^\"]*\" { printf("String : %s\n", yytext); }

\#[^\n]* { printf("Comment : %s\n", yytext); }

[ \t\n]+ { }

. { printf("Invalid Token : %s\n", yytext); }

%%

int main() {

    printf("Enter Python code:\n\n");

    yylex();

    return 0;
}

int yywrap() {

    return 1;
}