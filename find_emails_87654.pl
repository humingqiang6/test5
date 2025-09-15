#!/usr/bin/perl
use strict;
use warnings;

# Sample text containing email addresses
my $text = "Contact us at support\@example.com or sales\@company.org for more info. 
You can also reach John Doe at john.doe\@mail.net or visit our website.";

# Regular expression to match email addresses
my $email_regex = qr/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/;

# Find all email addresses in the text
while ($text =~ /($email_regex)/g) {
    print "Found email: $1\n";
}