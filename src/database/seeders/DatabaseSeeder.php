<?php

namespace Database\Seeders;

// use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use App\Models\User;
use App\Models\Tenant;
use Illuminate\Database\Seeder;

class DatabaseSeeder extends Seeder
{
    /**
     * Seed the application's database.
     *
     * @return void
     */
    public function run()
    {
        $user = User::factory()->create([
            'email' => 'admin@admin.com',
            'password' => bcrypt('password')
        ]);

        $tenant1 = Tenant::create(['id' => 't1']);
        $tenant1->domains()->create(['domain' => 't1.localhost']);

        $tenant2 = Tenant::create(['id' => 't2']);
        $tenant2->domains()->create(['domain' => 't2.localhost']);

        Tenant::all()->runForEach(function () {
            User::factory()->create([
                'email' => 'admin@tenant.com',
                'password' => bcrypt('password')
            ]);
        });
    }
}
