drop database if exists Jankun;
create database Jankun;
use Jankun;

create table User(
    uuid UUID primary key not null default UUID(),
    name text unique not null,
    email text unique not null,
    discord_id text unique,
    archived boolean not null default false
);

create table Job(
    uuid UUID primary key not null default UUID(),
    name text unique not null,
    binary_name text not null,
    binary_link text default null,
    template text not null,
    archived boolean not null default false
);

create table Test(
    uuid UUID primary key not null default UUID(),
    name text not null,
    str_input text not null,
    str_output text not null,
    job_uuid UUID not null,
    archived boolean not null default false,
    valid boolean not null default false,
    foreign key (job_uuid) references Job(uuid),
    unique (name, job_uuid),
    unique (str_input, str_output, job_uuid)
);
